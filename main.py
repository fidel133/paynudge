from flask import make_response
import re
import os, sqlite3
from datetime import date, datetime, timedelta
from functools import wraps
from urllib.parse import urlencode
from flask import Flask, Response, flash, g, redirect, render_template_string, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from config import NICHES
from billing import PLANS, get_plan_info, paystack_start, paystack_verify, valid_sig
from storage import db, enrich, ensure_history, month_ledger, next_month_iso, setup_db
from ui import ADMIN_UI, DASH_UI, EDIT_UI, EXP_UI, HIST_UI, LAND_UI, LOG_UI, PAGE, PRO_BOX, REG_UI

app = Flask(__name__)
setup_db()
try:
    _c = db()
except Exception:
    pass
from storage import DATABASE_URL, PgConn, DB_FILE
import sqlite3 as _sq
if DATABASE_URL:
    try:
        _p = PgConn(DATABASE_URL)
        _p.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS owner_name TEXT DEFAULT ''")
        _p.close()
    except Exception: pass
else:
    try:
        _s = _sq.connect(DB_FILE)
        _s.execute("ALTER TABLE users ADD COLUMN owner_name TEXT DEFAULT ''")
        _s.commit(); _s.close()
    except Exception: pass

@app.route("/icon.png")
def pwa_icon():
    import zlib, struct
    w = h = 192
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        for x in range(w):
            in_p = (58 <= x <= 78 and 46 <= y <= 146) or (78 <= x <= 126 and ((46 <= y <= 66) or (88 <= y <= 108))) or (114 <= x <= 134 and 46 <= y <= 108)
            raw.extend((255, 255, 255) if in_p else (15, 23, 42))
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    return Response(png, mimetype="image/png")

@app.route("/manifest.json")
def manifest():
    return Response('{"name":"PayNudge Kenya","short_name":"PayNudge","start_url":"/","display":"standalone","background_color":"#eef2f6","theme_color":"#0f172a","icons":[{"src":"/icon.png","sizes":"192x192","type":"image/png","purpose":"any maskable"},{"src":"/icon.png","sizes":"512x512","type":"image/png"}]}', mimetype="application/manifest+json")

@app.route("/sw.js")
def sw():
    return Response("self.addEventListener('fetch', e => {});", mimetype="application/javascript")

@app.route("/health")
def health(): return "OK", 200
app.secret_key = os.environ.get("SECRET_KEY", "emolga-paynudge-secret")
app.permanent_session_lifetime = timedelta(days=30)

import gzip
@app.after_request
def compress(resp):
    if "gzip" in request.headers.get("Accept-Encoding","") and resp.status_code == 200 and not resp.direct_passthrough:
        data = resp.get_data()
        if len(data) > 500:
            resp.set_data(gzip.compress(data, compresslevel=5))
            resp.headers["Content-Encoding"] = "gzip"
            resp.headers["Content-Length"] = len(resp.get_data())
    return resp

@app.teardown_appcontext
def close(e):
    c = g.pop("db", None)
    if c: c.close()

def guard(fn):
    @wraps(fn)
    def w(*a, **k): return fn(*a, **k) if "uid" in session else redirect(url_for("login"))
    return w

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        c, em = db(), request.form["email"].strip().lower()
        n = NICHES.get(request.form.get("niche", ""), NICHES["custom"])
        try:
            c.execute("INSERT INTO users (biz,owner_name,pay_info,id_lbl,c1_lbl,c2_lbl,email,pw_hash,plan,expires_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
                      (request.form["biz"].strip(), request.form.get("owner_name","").strip(), request.form["pay_info"].strip(), n["id_lbl"], n["c1"], n["c2"], em, generate_password_hash(request.form["pw"]), "trial", (date.today()+timedelta(days=30)).isoformat()))
            c.commit()
            session.permanent, session["uid"] = True, c.execute("SELECT id FROM users WHERE email=?", (em,)).fetchone()["id"]
            return redirect(url_for("home"))
        except Exception as e:
            try: c.rollback()
            except Exception: pass
            err = str(e).lower()
            if "unique" in err or "duplicate" in err or "integrity" in err:
                flash("Email already exists. Please Sign In instead.")
            else:
                flash(f"Registration error: {e}")
    opts = "".join(f'<option value="{k}">{v["label"]}</option>' for k, v in NICHES.items())
    return render_template_string(PAGE, content=REG_UI.format(opts=opts))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        ident = request.form.get("email", "").strip().lower()
        u = db().execute("SELECT * FROM users WHERE LOWER(TRIM(email))=? OR LOWER(TRIM(owner_name))=?", (ident, ident)).fetchone()
        if u and not u.get("email_verified", 1):
            flash("Please verify your email code first.")
        elif u and check_password_hash(u["pw_hash"], request.form["pw"]):
            session.permanent, session["uid"] = True, u["id"]
            return redirect(url_for("home"))
        flash("Wrong email or password.")
    return render_template_string(PAGE, content=LOG_UI)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/settings", methods=["POST"])
@guard
def settings():
    c = db()
    c.execute("UPDATE users SET biz=?,owner_name=?,pay_info=?,id_lbl=?,grace_days=?,c1_lbl=?,c2_lbl=? WHERE id=?",
              (request.form["biz"].strip(), request.form.get("owner_name","").strip(), request.form["pay_info"].strip(), request.form["id_lbl"].strip(),
               int(request.form["grace_days"]), request.form["c1_lbl"].strip(), request.form["c2_lbl"].strip(), session["uid"]))
    if request.form.get("new_pw"):
        c.execute("UPDATE users SET pw_hash=? WHERE id=?", (generate_password_hash(request.form["new_pw"]), session["uid"]))
    c.commit()
    return redirect(url_for("home"))

@app.route("/reset-month", methods=["POST"])
@guard
def reset_month():
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    rows = c.execute("SELECT * FROM records WHERE uid=?", (u["id"],)).fetchall()
    period = date.today().strftime("%b %Y")
    for r in rows:
        info = enrich(r, u)
        c.execute("INSERT INTO history (uid,period,unit_id,name,c1,c2,paid,bal,due,mpesa_ref,st) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                  (u["id"], period, r["unit_id"], r["name"], r["c1"], r["c2"], r["paid"], info["bal"], r["due"], r["mpesa_ref"], info["st"]))
        c.execute("UPDATE records SET paid=0,mpesa_ref='',paid_date='',reminded_at='',due=? WHERE id=?", (next_month_iso(r["due"]), r["id"]))
    c.commit()
    flash(f"Archived {len(rows)} records to {period} history & rolled due dates forward 1 month!")
    return redirect(url_for("home"))

@app.route("/history")
@guard
def history_view():
    c = db()
    rows = c.execute("SELECT * FROM history WHERE uid=? ORDER BY id DESC", (session["uid"],)).fetchall()
    return render_template_string(PAGE, content=render_template_string(HIST_UI, rows=rows))

@app.route("/robots.txt")
def robots():
    return Response("User-agent: *\nAllow: /\nSitemap: https://https://onrender.com/sitemap.xml", mimetype="text/plain")

@app.route("/sitemap.xml")
def sitemap():
    xml = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://https://onrender.com/</loc></url><url><loc>https://https://onrender.com/register</loc></url><url><loc>https://https://onrender.com/login</loc></url></urlset>'
    return Response(xml, mimetype="application/xml")

@app.route("/", methods=["GET", "POST"])
def home():
    if "uid" not in session: return render_template_string(PAGE, content=LAND_UI)
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    plan_key, p_info, exp_str, days_left, expired = get_plan_info(u)
    if expired and u["plan"] != "expired":
        c.execute("UPDATE users SET plan='expired' WHERE id=?", (u["id"],))
        c.commit()
    cur_cnt = c.execute("SELECT COUNT(*) as cnt FROM records WHERE uid=?", (u["id"],)).fetchone()["cnt"]
    if request.method == "POST":
        if request.form.get("action") == "bulk_meters":
            nr = float(request.form.get("water_rate") or 200)
            c.execute("UPDATE users SET water_rate=? WHERE id=?", (nr, u["id"]))
            mos = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
            for r in c.execute("SELECT * FROM records WHERE uid=?", (u["id"],)).fetchall():
                rid, rb = r["id"], float(r.get("c1") or 0)
                st_s = request.form.get(f"st_{rid}", "").strip()
                if not st_s: continue
                prev, last_w = float(st_s), float(r.get("c2") or 0)
                for mo in mos:
                    vs = request.form.get(f"m_{rid}_{mo}", "").strip()
                    if not vs: continue
                    curr = float(vs)
                    units = max(0.0, curr - prev)
                    wb = units * nr
                    c.execute("DELETE FROM meter_logs WHERE record_id=? AND month_label=?", (rid, mo))
                    c.execute("INSERT INTO meter_logs (user_id,record_id,month_label,prev_reading,curr_reading,units_used,unit_rate,water_bill,base_rent,total_bill) VALUES (?,?,?,?,?,?,?,?,?,?)",
                              (u["id"], rid, mo, prev, curr, units, nr, wb, rb, rb + wb))
                    prev, last_w = curr, wb
                c.execute("UPDATE records SET c2=?, last_meter=? WHERE id=?", (last_w, prev, rid))
            c.commit()
            flash("All 12-month meter readings calculated & saved!")
            return redirect(url_for("home"))
        if expired:
            flash("Your cycle ended. Pick a plan above (from KES 400) to unlock!")
            return redirect(url_for("home"))
        if cur_cnt >= p_info["max_units"]:
            flash(f"Your {p_info['name']} plan covers max {p_info['max_units']} units. Upgrade above to add more!")
            return redirect(url_for("home"))
        c.execute("INSERT INTO records (uid,unit_id,name,phone,c1,c2,due,freq) VALUES (?,?,?,?,?,?,?,?)",
                  (u["id"], request.form["unit_id"].strip(), request.form["name"].strip(), request.form["phone"].strip(),
                   float(request.form.get("c1") or 0), float(request.form.get("c2") or 0), request.form["due"], request.form.get("freq","monthly")))
        c.commit()
        return redirect(url_for("home"))
    q, tab = request.args.get("q", "").strip().lower(), request.args.get("tab", "all")
    def _nat_key(rec):
        uid_txt = (rec.get("unit_id") or "").strip().lower()
        return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', uid_txt)]

    recs = [{**enrich(r, u), "months": month_ledger(r, u)} for r in c.execute("SELECT * FROM records WHERE uid=?", (u["id"],)).fetchall()]
    recs.sort(key=_nat_key)
    all_recs_full = list(recs)
    unpaid_tot, over_cnt, coll_tot = sum(r["bal"] for r in recs if r["bal"] > 0), sum(1 for r in recs if r["st"] == "OVERDUE"), sum(float(r["paid"]) for r in recs)
    if q: recs = [r for r in recs if q in r["name"].lower() or q in (r["unit_id"] or "").lower() or q in (r["mpesa_ref"] or "").lower()]
    if tab == "overdue": recs = [r for r in recs if r["st"] == "OVERDUE"]
    elif tab == "unpaid": recs = [r for r in recs if r["bal"] > 0]
    elif tab == "paid": recs = [r for r in recs if r["bal"] <= 0]
    grp = request.args.get("grp", "").strip()
    groups = sorted({(r["unit_id"].split("-")[0].split("/")[0].strip()) for r in recs if r.get("unit_id") and ("-" in r["unit_id"] or "/" in r["unit_id"])})
    grp_stats = []
    if plan_key == "agency" and groups:
        for g in groups:
            g_recs = [r for r in all_recs_full if (r.get("unit_id") or "").startswith(g)]
            grp_stats.append({
                "name": g,
                "units": len(g_recs),
                "collected": sum(float(r["paid"]) for r in g_recs),
                "pending": sum(float(r["bal"]) for r in g_recs if r["bal"] > 0),
                "expected": sum(float(r["paid"]) + max(0.0, float(r["bal"])) for r in g_recs),
            })
    if grp and plan_key == "agency":
        recs = [r for r in recs if (r.get("unit_id") or "").startswith(grp)]
    banner = render_template_string(PRO_BOX, u=u, days_left=max(days_left,0), expired=expired, p_info=p_info, cur_cnt=cur_cnt, plan_key=plan_key, groups=groups, grp=grp, grp_stats=grp_stats)
    next_over = next((r for r in recs if r["st"] == "OVERDUE" and not r["reminded_at"]), next((r for r in recs if r["st"] == "OVERDUE"), None))
    mos = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    m_rate = float(u.get("water_rate") or 200)
    m_matrix = {}
    m_starts = {r["id"]: int(r.get("last_meter") or 0) for r in all_recs_full}
    for lg in c.execute("SELECT * FROM meter_logs WHERE user_id=? ORDER BY id ASC", (u["id"],)).fetchall():
        rid, ml = lg["record_id"], lg["month_label"]
        m_matrix.setdefault(rid, {})[ml] = {"r": lg["curr_reading"], "t": lg["total_bill"]}
        if ml == "Jan": m_starts[rid] = int(lg["prev_reading"])
    body = banner + render_template_string(DASH_UI, mos=mos, m_rate=m_rate, m_matrix=m_matrix, m_starts=m_starts, m_recs=all_recs_full, u=u, recs=recs, q=q, tab=tab, unpaid_tot=unpaid_tot, over_cnt=over_cnt, coll_tot=coll_tot, next_over=next_over)
    return render_template_string(PAGE, content=body)

@app.route("/edit/<int:rid>", methods=["GET", "POST"])
@guard
def edit(rid):
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    r = c.execute("SELECT * FROM records WHERE id=? AND uid=?", (rid, u["id"])).fetchone()
    if not r: return redirect(url_for("home"))
    if request.method == "POST":
        c.execute("UPDATE records SET unit_id=?,name=?,phone=?,due=?,c1=?,c2=?,paid=?,mpesa_ref=? WHERE id=? AND uid=?",
                  (request.form["unit_id"].strip(), request.form["name"].strip(), request.form["phone"].strip(), request.form["due"],
                   float(request.form.get("c1") or 0), float(request.form.get("c2") or 0), float(request.form.get("paid") or 0),
                   request.form.get("mpesa_ref", "").strip().upper(), rid, u["id"]))
        c.commit()
        return redirect(url_for("home"))
    return render_template_string(PAGE, content=render_template_string(EDIT_UI, u=u, r=r))

@app.route("/pay/<int:rid>", methods=["POST"])
@guard
def pay(rid):
    c = db()
    r = c.execute("SELECT * FROM records WHERE id=? AND uid=?", (rid, session["uid"])).fetchone()
    if r:
        bal = (float(r["c1"]) + float(r["c2"])) - float(r["paid"])
        amt = float(request.form["amt"]) if request.form.get("amt") else max(bal, 0)
        ref = request.form.get("ref", "").strip().upper() or r["mpesa_ref"]
        c.execute("UPDATE records SET paid=paid+?,mpesa_ref=?,paid_date=? WHERE id=?", (amt, ref, date.today().isoformat(), rid))
        c.commit()
    return redirect(url_for("home"))

@app.route("/del/<int:rid>")
@guard
def delete(rid):
    c = db()
    c.execute("DELETE FROM records WHERE id=? AND uid=?", (rid, session["uid"]))
    c.commit()
    return redirect(url_for("home"))

@app.route("/export/<target>")
@guard
def export(target):
    c = db()
    u_raw = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    if not u_raw:
        return redirect(url_for("login"))
    u = dict(u_raw)
    if get_plan_info(u)[4]:
        flash("Subscription expired. Renew from KES 400 to continue.")
        return redirect(url_for("home"))
    grp_name = request.args.get("grp", "").strip()
    if target == "all":
        raw_recs = c.execute("SELECT * FROM records WHERE uid=?", (session["uid"],)).fetchall()
    elif target == "group":
        if get_plan_info(u)[0] != "agency":
            flash("Single-property export requires the KES 2,000 Agency plan.")
            return redirect(url_for("home"))
        all_recs = c.execute("SELECT * FROM records WHERE uid=?", (session["uid"],)).fetchall()
        raw_recs = [r for r in all_recs if (dict(r).get("unit_id") or "").startswith(grp_name)]
    else:
        raw_recs = c.execute("SELECT * FROM records WHERE id=? AND uid=?", (target, session["uid"])).fetchall()
    lgs = {lg["record_id"]: lg for lg in c.execute("SELECT * FROM meter_logs WHERE user_id=? ORDER BY id ASC", (session["uid"],)).fetchall()}
    recs = sorted(
        [{**enrich(dict(r), u), "months": month_ledger(dict(r), u), "mtr": (f"{lgs[r['id']]['month_label']}: {int(float(lgs[r['id']]['prev_reading'] or 0))} -> {int(float(lgs[r['id']]['curr_reading'] or 0))} ({int(float(lgs[r['id']]['units_used'] or 0))}u @ KES {int(float(lgs[r['id']]['unit_rate'] or 0))})" if r["id"] in lgs else "")} for r in raw_recs],
        key=lambda x: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', (x.get("unit_id") or "").strip().lower())]
    )
    if request.args.get("fmt") == "csv":
        u_lbl = u.get("unit_lbl") or "Unit"
        c1_lbl = u.get("c1_lbl") or "Amount 1"
        c2_lbl = u.get("c2_lbl") or "Amount 2"
        lines = [f"{u_lbl},Name,Phone,{c1_lbl},{c2_lbl},Paid,Balance,Due,Ref,Status"] + [
            f"{r.get('unit_id','')},{r.get('name','')},{r.get('phone','')},{r.get('c1',0)},{r.get('c2',0)},{r.get('paid',0)},{r.get('bal',0)},{r.get('due','')},{r.get('mpesa_ref','')},{r.get('st','')}"
            for r in recs
        ]
        safe_tag = "".join(ch if ch.isalnum() else "_" for ch in (grp_name if target == "group" and grp_name else (u.get("biz") or "PayNudge")))
        return Response("\n".join(lines), mimetype="text/csv", headers={"Content-Disposition": f"attachment;filename={safe_tag}_report.csv"})
    title = (f"Property: {grp_name}" if grp_name else "All Properties") if target == "group" else ("All Records" if target == "all" else (recs[0]["name"] if recs else "Statement"))
    _col = sum(float(r["paid"]) for r in recs)
    _due = sum(float(r["bal"]) for r in recs)
    _tot = sum(float(r["c1"]) + float(r["c2"]) for r in recs)
    body = render_template_string(
        EXP_UI,
        u=u,
        recs=recs,
        title=title,
        target=target,
        grp_name=grp_name,
        today=date.today().isoformat(),
        col=_col,
        col_t=_col,
        due=_due,
        due_t=_due,
        due_tot=_due,
        bal_t=_due,
        tot=_tot,
        tot_t=_tot, coll=_col
    )
    return render_template_string(PAGE, content=body)

@app.route("/wa/<int:rid>")
@guard
def wa_go(rid):
    if get_plan_info(db().execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone())[4]:
        flash("Subscription expired. Renew from KES 400 to continue.")
        return redirect(url_for("home"))
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    r = c.execute("SELECT * FROM records WHERE id=? AND uid=?", (rid, u["id"])).fetchone()
    if not r: return redirect(url_for("home"))
    c.execute("UPDATE records SET reminded_at=? WHERE id=?", (datetime.now().strftime("%d %b %H:%M"), rid))
    c.commit()
    info = enrich(r, u)
    ms = month_ledger(r, u)
    paid_m = ", ".join(m["lbl"] for m in ms if m["st"]=="PAID") or "None"
    due_m = ", ".join(m["lbl"] for m in ms if m["st"]!="PAID") or "None"
    m_line = f"\n• Paid Months: {paid_m}\n• Unpaid Months: {due_m}"
    pay_line = f"\nPay via: {u['pay_info']}. Thank you." if u["pay_info"] else "\nThank you."
    pay_line += "" if u["plan"] == "pro" else "\n\n— Sent via PayNudge Kenya (https://paynudge-h8aq.onrender.com)"
    overpaid = max(0.0, float(r["paid"]) - float(info["tot"]))
    if overpaid > 0:
        monthly_bill = float(r["c1"]) + float(r["c2"])
        next_month_bal = max(0.0, monthly_bill - overpaid)
        footer = "" if u["plan"] == "pro" else "\n— Sent via PayNudge Kenya (https://onrender.com)"
        msg = (
            f"Asante {r['name']} ({u['id_lbl']}: {r['unit_id'] or '-'})! Thank you for your payment to {u['biz']}.\n"
            f"• {u['c1_lbl']}: KES {float(r['c1']):,.0f}\n"
            f"• {u['c2_lbl']}: KES {float(r['c2']):,.0f}\n"
            f"• Total Billed: KES {info['tot']:,.0f}\n"
            f"• Paid: KES {float(r['paid']):,.0f}\n"
            f"• Overpayment Credit: KES {overpaid:,.0f}\n"
            f"• Current Balance Due: KES 0\n"
            f"• Next Month Balance Remaining: KES {next_month_bal:,.0f} (out of KES {monthly_bill:,.0f}){m_line}\n"
            f"We truly appreciate your prompt payment!{footer}"
        )
    else:
        msg = (
            f"Hello {r['name']} ({u['id_lbl']}: {r['unit_id'] or '-'}), reminder from {u['biz']}:\n"
            f"• {u['c1_lbl']}: KES {float(r['c1']):,.0f}\n"
            f"• {u['c2_lbl']}: KES {float(r['c2']):,.0f}\n"
            f"• Paid: KES {float(r['paid']):,.0f}\n"
            f"• Balance Due: KES {info['bal']:,.0f} (Due: {r['due']}).{m_line}"
            f"{pay_line}"
        )
    phone = "".join(filter(str.isdigit, r["phone"]))
    if phone.startswith("0") and len(phone) == 10: phone = "254" + phone[1:]
    elif len(phone) == 9 and phone[0] in ("7", "1"): phone = "254" + phone
    return redirect(f"https://wa.me/{phone}?" + urlencode({"text": msg}))

def _is_super_admin():
    uid = session.get("uid")
    if not uid:
        return False
    u = db().execute("SELECT email FROM users WHERE id=?", (uid,)).fetchone()
    return bool(u and (dict(u).get("email") or "").strip().lower() == "fnorvine@gmail.com")

@app.route("/admin")
def admin_panel():
    if not _is_super_admin(): return "Unauthorized", 403
    key = request.args.get("key", os.environ.get("ADMIN_KEY", "emolga2026"))
    c = db()
    all_users = c.execute("SELECT u.*, (SELECT COUNT(*) FROM records r WHERE r.uid=u.id) as cnt FROM users u ORDER BY LOWER(COALESCE(u.biz, '')) ASC, LOWER(COALESCE(u.email, '')) ASC").fetchall()
    return render_template_string(PAGE, content=render_template_string(ADMIN_UI, all_users=all_users, key=key, today=date.today().isoformat()))

@app.route("/admin/delete/<int:uid>")
def admin_delete(uid):
    if not is_super_admin(): return "Unauthorized", 403
    key = request.args.get("key", os.environ.get("ADMIN_KEY", "emolga2026"))
    c = db()
    u = c.execute("SELECT email FROM users WHERE id=?", (uid,)).fetchone()
    if u and (u.get("email") or "").lower() not in ("lenzy@gmail.com", "fnorvine@gmail.com"):
        c.execute("DELETE FROM meter_logs WHERE user_id=?", (uid,))
        c.execute("DELETE FROM history WHERE uid=?", (uid,))
        c.execute("DELETE FROM records WHERE uid=?", (uid,))
        c.execute("DELETE FROM users WHERE id=?", (uid,))
        c.commit()
    return redirect(url_for("admin_panel", key=key))

@app.route("/admin/renew/<int:uid>")
def admin_renew(uid):
    if not _is_super_admin(): return "Unauthorized", 403
    key = request.args.get("key", os.environ.get("ADMIN_KEY", "emolga2026"))
    c = db()
    u = c.execute("SELECT expires_at FROM users WHERE id=?", (uid,)).fetchone()
    if u:
        base = max(date.today(), date.fromisoformat(u["expires_at"])) if u["expires_at"] else date.today()
        new_exp = (base + timedelta(days=30)).isoformat()
        c.execute("UPDATE users SET plan='pro', expires_at=? WHERE id=?", (new_exp, uid))
        c.commit()
    return redirect(url_for("admin_panel", key=key))

def extend_user_30d(uid):
    c = db()
    u = c.execute("SELECT expires_at FROM users WHERE id=?", (uid,)).fetchone()
    if u:
        base = max(date.today(), date.fromisoformat(u["expires_at"])) if u["expires_at"] else date.today()
        new_exp = (base + timedelta(days=30)).isoformat()
        c.execute("UPDATE users SET plan='pro', expires_at=? WHERE id=?", (new_exp, uid))
        c.commit()

def activate_plan(uid, pk):
    if pk not in ("lite", "standard", "pro", "agency"): pk = "pro"
    c = db()
    u = c.execute("SELECT expires_at FROM users WHERE id=?", (uid,)).fetchone()
    if not u: return
    base = max(date.today(), date.fromisoformat(u["expires_at"])) if u["expires_at"] else date.today()
    c.execute("UPDATE users SET plan=?, expires_at=? WHERE id=?", (pk, (base + timedelta(days=30)).isoformat(), uid))
    c.commit()

@app.route("/admin/renew_plan/<int:uid>/<pk>")
def admin_renew_plan(uid, pk):
    key = request.args.get("key", "")
    if key != os.environ.get("ADMIN_KEY", "emolga2026"): return "Unauthorized", 403
    activate_plan(uid, pk)
    return redirect(url_for("admin_panel", key=key))

@app.route("/paystack/init/<pk>")
@guard
def paystack_init(pk):
    if pk not in ("lite", "standard", "pro", "agency"): return redirect(url_for("home"))
    uid = session["uid"]
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (u["id"],)).fetchone()
    cnt = c.execute("SELECT COUNT(*) as cnt FROM records WHERE uid=?", (u["id"],)).fetchone()["cnt"]
    plan = PLANS[pk]
    if cnt > plan["max_units"]:
        flash(f"You have {cnt} units. {plan['name']} only allows up to {plan['max_units']} units—pick a higher plan.")
        return redirect(url_for("home"))
    app_url = os.environ.get("APP_URL", request.url_root.rstrip("/")).rstrip("/")
    try:
        auth_url, err = paystack_start(u["email"], plan["price"], f"{app_url}/paystack/callback", {"uid": uid, "pk": pk})
        if auth_url: return redirect(auth_url)
        flash("Paystack: " + str(err))
    except Exception:
        flash("Paystack connection failed. Try Manual M-Pesa below.")
    return redirect(url_for("home"))

@app.route("/paystack/callback")
def paystack_callback():
    try:
        meta = paystack_verify(request.args.get("reference", "").strip())
        if meta and meta.get("uid"):
            pk = meta.get("pk", "pro")
            activate_plan(int(meta["uid"]), pk)
            flash(f"Payment confirmed! {PLANS[pk]['name']} unlocked for 30 days.")
    except Exception:
        flash("Payment verification pending.")
    return redirect(url_for("home"))

@app.route("/paystack/webhook", methods=["POST"])
def paystack_webhook():
    raw = request.get_data()
    if not valid_sig(raw, request.headers.get("x-paystack-signature", "")):
        return "Invalid", 401
    ev = __import__("json").loads(raw.decode("utf-8") or "{}")
    if ev.get("event") == "charge.success":
        meta = (ev.get("data") or {}).get("metadata") or {}
        if meta.get("uid"): activate_plan(int(meta["uid"]), meta.get("pk", "pro"))
    return "OK", 200

@app.route("/subscribe")
@guard
def subscribe():
    pk = request.args.get("plan", "lite")
    if pk not in ("lite", "standard", "pro", "agency"): pk = "lite"
    plan = PLANS[pk]
    admin_ph = os.environ.get("ADMIN_PHONE", "254733500407").strip()
    c = db()
    cnt = c.execute("SELECT COUNT(*) as cnt FROM records WHERE uid=?", (session["uid"],)).fetchone()["cnt"]
    if cnt > plan["max_units"]:
        flash(f"You have {cnt} units. {plan['name']} only covers up to {plan['max_units']} units—please select a higher plan.")
        return redirect(url_for("home"))
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    owner = dict(u).get("owner_name") or "-"
    cap_txt = "Unlimited units" if plan["max_units"] > 9000 else f"up to {plan['max_units']} units"
    msg = (
        f"Hello! I have paid KES {plan['price']:,} for the PayNudge {plan['name']} plan ({cap_txt}) for 30 days.\n"
        f"- Name: {owner}\n"
        f"- Business: {u['biz']}\n"
        f"- Email: {u['email']}\n"
        f"- M-Pesa code: "
    )
    return redirect(f"https://wa.me/{admin_ph}?" + urlencode({"text": msg}))

@app.route("/rcpt/<int:rid>")
@guard
def wa_rcpt(rid):
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    r = c.execute("SELECT * FROM records WHERE id=? AND uid=?", (rid, u["id"])).fetchone()
    if not r: return redirect(url_for("home"))
    info = enrich(r, u)
    lg = c.execute("SELECT * FROM meter_logs WHERE record_id=? ORDER BY id DESC LIMIT 1", (rid,)).fetchone()
    mtr_line = f"\n- Water ({lg['month_label']}): {int(float(lg['prev_reading'] or 0))} -> {int(float(lg['curr_reading'] or 0))} ({int(float(lg['units_used'] or 0))}u @ KES {int(float(lg['unit_rate'] or 0))})" if lg else ""
    ref_line = f"\n• M-Pesa Ref: {r['mpesa_ref']}" if r["mpesa_ref"] else ""
    overpaid = max(0.0, float(r['paid']) - float(info['tot']))
    if overpaid > 0:
        msg = (
            f"Payment Receipt from {u['biz']}:\n"
            f"Asante {r['name']} ({u['id_lbl']}: {r['unit_id'] or '-'})! Thank you so much for your prompt payment.\n"
            f"- Total Billed: KES {info['tot']:,.0f}\n"
            f"- Amount Paid: KES {float(r['paid']):,.0f}{mtr_line}{ref_line}\n"
            f"- Overpayment Credit: KES {overpaid:,.0f} (credited toward your next bill)\n"
            f"- Balance Remaining: KES 0\n"
            f"We truly appreciate your business!"
        )
    else:
        msg = (
            f"Payment Receipt from {u['biz']}:\n"
            f"Hello {r['name']} ({u['id_lbl']}: {r['unit_id'] or '-'}), we confirm receipt of your payment.\n"
            f"- Total Billed: KES {info['tot']:,.0f}\n"
            f"- Amount Paid: KES {float(r['paid']):,.0f}{mtr_line}{ref_line}\n"
            f"- Balance Remaining: KES {max(0.0, float(info['bal'])):,.0f}\n"
            f"Thank you for your business!"
        )
    phone = "".join(filter(str.isdigit, r["phone"]))
    if phone.startswith("0") and len(phone) == 10: phone = "254" + phone[1:]
    elif len(phone) == 9 and phone[0] in ("7", "1"): phone = "254" + phone
    return redirect(f"https://wa.me/{phone}?" + urlencode({"text": msg}))








import random, smtplib, csv, io
from email.message import EmailMessage

def send_otp_email(to_email, code):
    sender, pwd = os.environ.get("SMTP_EMAIL", "").strip(), os.environ.get("SMTP_PASS", "").replace(" ", "").strip()
    if not sender or not pwd: return False
    try:
        msg = EmailMessage()
        msg["Subject"] = f"PayNudge Verification Code: {code}"
        msg["From"] = f"PayNudge Kenya <{sender}>"
        msg["To"] = to_email
        msg.set_content(f"Your PayNudge 6-digit verification code is: {code}")
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as smtp:
            smtp.login(sender, pwd)
            smtp.send_message(msg)
        return True
    except Exception as e:
        print("SMTP error:", e)
        return False

@app.route("/verify-email", methods=["GET", "POST"])
def verify_email():
    em = session.get("verify_email")
    if not em: return redirect(url_for("login"))
    if request.method == "POST":
        if request.form.get("code", "").strip() == session.get("verify_code"):
            c = db()
            c.execute("UPDATE users SET email_verified=1 WHERE email=?", (em,))
            c.commit()
            uid = c.execute("SELECT id FROM users WHERE email=?", (em,)).fetchone()["id"]
            session.pop("verify_email", None); session.pop("verify_code", None)
            session.permanent, session["uid"] = True, uid
            flash("Email verified!")
            return redirect(url_for("home"))
        flash("Wrong 6-digit code.")
    body = f"""<div class="panel"><h2>Verify Email</h2><p>Enter the 6-digit code sent to <b>{em}</b></p>
    <form method="POST"><input type="text" name="code" maxlength="6" placeholder="123456" required style="text-align:center;font-size:20px;letter-spacing:4px">
    <button class="btn-dark" style="color:#fff">Verify</button></form></div>"""
    return render_template_string(PAGE, content=body, title="Verify Email")

@app.route("/reset-pw", methods=["GET", "POST"])
def reset_pw():
    step = session.get("reset_step", 1)
    if request.method == "POST":
        if request.form.get("action") == "send_code":
            em = request.form.get("email", "").strip().lower()
            if not db().execute("SELECT id FROM users WHERE LOWER(TRIM(email))=?", (em,)).fetchone():
                flash("No account found with that email.")
            else:
                code = str(random.randint(100000, 999999))
                session["reset_email"], session["reset_code"], session["reset_step"] = em, code, 2
                if send_otp_email(em, code):
                    flash(f"Reset code sent to {em}.")
                    return redirect("/reset-pw")
                flash("Email failed. Check SMTP_EMAIL / SMTP_PASS on Render.")
        elif request.form.get("action") == "confirm_reset":
            if request.form.get("code", "").strip() != session.get("reset_code"):
                flash("Wrong 6-digit code.")
            elif len(request.form.get("new_pw", "").strip()) < 4:
                flash("Password too short.")
            else:
                c = db()
                c.execute("UPDATE users SET pw_hash=?, email_verified=1 WHERE LOWER(TRIM(email))=?",
                          (generate_password_hash(request.form["new_pw"].strip()), session.get("reset_email")))
                c.commit()
                for k in ("reset_email", "reset_code", "reset_step"): session.pop(k, None)
                flash("Password updated! Sign in now.")
                return redirect(url_for("login"))
    if step == 2:
        body = """<div class="panel"><h2>Enter Reset Code</h2><form method="POST"><input type="hidden" name="action" value="confirm_reset">
        <p><input type="text" name="code" maxlength="6" placeholder="6-Digit Code" required></p>
        <p><input type="password" name="new_pw" placeholder="New Password" required></p>
        <button class="btn-dark" style="color:#fff">Update Password</button></form></div>"""
    else:
        body = """<div class="panel"><h2>Reset Password</h2><form method="POST"><input type="hidden" name="action" value="send_code">
        <p><input type="email" name="email" placeholder="Registered Email" required></p>
        <button class="btn-dark" style="color:#fff">Send 6-Digit Code</button></form>
        <p><a href="/login">← Back to Sign In</a></p></div>"""
    return render_template_string(PAGE, content=body, title="Reset Password")

@app.route("/meters-csv")
@guard
def meters_csv():
    c = db()
    u = {"id": session["uid"]}
    mos = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    recs = c.execute("SELECT * FROM records WHERE uid=? ORDER BY unit_id ASC, id ASC", (u["id"],)).fetchall()
    logs = c.execute("SELECT * FROM meter_logs WHERE user_id=? ORDER BY id ASC", (u["id"],)).fetchall()
    n = lambda v: int(float(v or 0))
    matrix, starts = {}, {r["id"]: n(r.get("last_meter")) for r in recs}
    for lg in logs:
        rid, ml = lg["record_id"], lg["month_label"]
        matrix.setdefault(rid, {})[ml] = f"{n(lg.get('curr_reading'))} ({n(lg.get('units_used'))}u = KES {n(lg.get('total_bill'))})"
        if ml == "Jan": starts[rid] = n(lg.get("prev_reading"))
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["House", "Tenant", "Base Rent (KES)", "Prev Reading"] + mos)
    for r in recs:
        rid = r["id"]
        w.writerow([r["unit_id"], r["name"], int(float(r.get("c1") or 0)), starts.get(rid, 0)] + [matrix.get(rid, {}).get(m, "") for m in mos])
    resp = make_response(out.getvalue())
    resp.headers["Content-Disposition"] = "attachment; filename=PayNudge_12Month_Water_Sheet.csv"
    resp.headers["Content-Type"] = "text/csv"
    return resp



@app.route("/delete-account", methods=["POST"])
@guard
def delete_account():
    c = db()
    uid = session["uid"]
    u = c.execute("SELECT * FROM users WHERE id=?", (uid,)).fetchone()
    pw = request.form.get("confirm_pw", "").strip()
    if not u or not check_password_hash(u["pw_hash"], pw):
        flash("Incorrect password. Account not deleted.")
        return redirect("/")
    c.execute("DELETE FROM meter_logs WHERE user_id=?", (uid,))
    c.execute("DELETE FROM history WHERE uid=?", (uid,))
    c.execute("DELETE FROM records WHERE uid=?", (uid,))
    c.execute("DELETE FROM users WHERE id=?", (uid,))
    c.commit()
    session.clear()
    flash("Your account and all records were permanently deleted.")
    return redirect("/")

if __name__ == "__main__":
    setup_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
