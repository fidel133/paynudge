import os, sqlite3
from datetime import date, datetime, timedelta
from functools import wraps
from urllib.parse import urlencode
from flask import Flask, Response, flash, g, redirect, render_template_string, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from config import NICHES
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
        u = db().execute("SELECT * FROM users WHERE email=?", (request.form["email"].strip().lower(),)).fetchone()
        if u and check_password_hash(u["pw_hash"], request.form["pw"]):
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
    exp_str = u["expires_at"] or (date.today()+timedelta(days=30)).isoformat()
    days_left = (date.fromisoformat(exp_str) - date.today()).days
    expired = days_left < 0
    if request.method == "POST":
        if expired:
            flash("Your 30-day cycle ended. Tap Pay KES 1,500 above to unlock another 30 days!")
            return redirect(url_for("home"))
        c.execute("INSERT INTO records (uid,unit_id,name,phone,c1,c2,due,freq) VALUES (?,?,?,?,?,?,?,?)",
                  (u["id"], request.form["unit_id"].strip(), request.form["name"].strip(), request.form["phone"].strip(),
                   float(request.form.get("c1") or 0), float(request.form.get("c2") or 0), request.form["due"], request.form.get("freq","monthly")))
        c.commit()
        return redirect(url_for("home"))
    q, tab = request.args.get("q", "").strip().lower(), request.args.get("tab", "all")
    recs = [{**enrich(r, u), "months": month_ledger(r, u)} for r in c.execute("SELECT * FROM records WHERE uid=? ORDER BY due ASC", (u["id"],)).fetchall()]
    unpaid_tot, over_cnt, coll_tot = sum(r["bal"] for r in recs if r["bal"] > 0), sum(1 for r in recs if r["st"] == "OVERDUE"), sum(float(r["paid"]) for r in recs)
    if q: recs = [r for r in recs if q in r["name"].lower() or q in (r["unit_id"] or "").lower() or q in (r["mpesa_ref"] or "").lower()]
    if tab == "overdue": recs = [r for r in recs if r["st"] == "OVERDUE"]
    elif tab == "unpaid": recs = [r for r in recs if r["bal"] > 0]
    elif tab == "paid": recs = [r for r in recs if r["bal"] <= 0]
    banner = render_template_string(PRO_BOX, u=u, days_left=max(days_left,0), expired=expired)
    next_over = next((r for r in recs if r["st"] == "OVERDUE" and not r["reminded_at"]), next((r for r in recs if r["st"] == "OVERDUE"), None))
    body = banner + render_template_string(DASH_UI, u=u, recs=recs, q=q, tab=tab, unpaid_tot=unpaid_tot, over_cnt=over_cnt, coll_tot=coll_tot, next_over=next_over)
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
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    rows = c.execute("SELECT * FROM records WHERE uid=?", (u["id"],)).fetchall() if target == "all" else c.execute("SELECT * FROM records WHERE id=? AND uid=?", (target, u["id"])).fetchall()
    recs = [enrich(r, u) for r in rows]
    if request.args.get("fmt") == "csv":
        lines = [f"{u['id_lbl']},Name,Phone,{u['c1_lbl']},{u['c2_lbl']},Paid,Balance,Due,Ref,Status"] + [f"{r['unit_id']},{r['name']},{r['phone']},{r['c1']},{r['c2']},{r['paid']},{r['bal']},{r['due']},{r['mpesa_ref']},{r['st']}" for r in recs]
        return Response("\n".join(lines), mimetype="text/csv", headers={"Content-Disposition": f"attachment;filename={u['biz']}_report.csv"})
    title = "All Records" if target == "all" else (recs[0]["name"] if recs else "Statement")
    body = render_template_string(EXP_UI, u=u, recs=recs, target=target, title=title, today=date.today().isoformat(), coll=sum(float(r["paid"]) for r in recs), due_tot=sum(r["bal"] for r in recs))
    return render_template_string(PAGE, content=body)

@app.route("/wa/<int:rid>")
@guard
def wa_go(rid):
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
    msg = (
        f"Hello {r['name']} ({u['id_lbl']}: {r['unit_id'] or '-'}), reminder from {u['biz']}:\n"
        f"• {u['c1_lbl']}: KES {float(r['c1']):,.0f}\n"
        f"• {u['c2_lbl']}: KES {float(r['c2']):,.0f}\n"
        f"• Paid: KES {float(r['paid']):,.0f}\n"
        f"Balance Due: KES {info['bal']:,.0f} (Due: {r['due']}).{m_line}"
        f"{pay_line}"
    )
    phone = "".join(filter(str.isdigit, r["phone"]))
    if phone.startswith("0") and len(phone) == 10: phone = "254" + phone[1:]
    elif len(phone) == 9 and phone[0] in ("7", "1"): phone = "254" + phone
    return redirect("whatsapp://send?" + urlencode({"phone": phone, "text": msg}))

@app.route("/admin")
def admin_panel():
    key = request.args.get("key", "")
    if key != os.environ.get("ADMIN_KEY", "emolga2026"): return "Unauthorized", 403
    c = db()
    all_users = c.execute("SELECT u.*, (SELECT COUNT(*) FROM records r WHERE r.uid=u.id) as cnt FROM users u ORDER BY u.id DESC").fetchall()
    return render_template_string(PAGE, content=render_template_string(ADMIN_UI, all_users=all_users, key=key, today=date.today().isoformat()))

@app.route("/admin/renew/<int:uid>")
def admin_renew(uid):
    key = request.args.get("key", "")
    if key != os.environ.get("ADMIN_KEY", "emolga2026"): return "Unauthorized", 403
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

@app.route("/subscribe")
@guard
def subscribe():
    admin_ph = os.environ.get("ADMIN_PHONE", "254733500407").strip()
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    owner = dict(u).get("owner_name") or "-"
    msg = (
        f"Hello! I have paid KES 1,500 to renew my PayNudge account for 30 days.\n"
        f"• Name: {owner}\n"
        f"• Business: {u['biz']}\n"
        f"• Email: {u['email']}\n"
        f"• M-Pesa Code: "
    )
    return redirect("whatsapp://send?" + urlencode({"phone": admin_ph, "text": msg}))

@app.route("/paystack/verify")
@guard
def paystack_verify():
    import json, urllib.request
    sk = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
    ref = request.args.get("reference", "").strip()
    if sk and ref:
        req = urllib.request.Request(f"https://paystack.co{ref}", headers={"Authorization": f"Bearer {sk}"})
        try:
            res = json.loads(urllib.request.urlopen(req, timeout=15).read().decode())
            if res.get("status") and res["data"].get("status") == "success":
                extend_user_30d(session["uid"])
                flash("Payment confirmed! Your subscription is extended by +30 days.")
                return redirect(url_for("home"))
        except Exception:
            pass
    flash("Could not verify payment yet. If M-Pesa deducted funds, refresh in 10 seconds.")
    return redirect(url_for("home"))

@app.route("/paystack/webhook", methods=["POST"])
def paystack_webhook():
    import hashlib, hmac, json
    sk = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
    raw = request.get_data()
    sig = request.headers.get("x-paystack-signature", "")
    if not sk or hmac.new(sk.encode(), raw, hashlib.sha512).hexdigest() != sig:
        return "Invalid signature", 401
    event = json.loads(raw.decode())
    if event.get("event") == "charge.success":
        uid = event.get("data", {}).get("metadata", {}).get("uid")
        if uid:
            extend_user_30d(int(uid))
    return "OK", 200

@app.route("/rcpt/<int:rid>")
@guard
def wa_rcpt(rid):
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    r = c.execute("SELECT * FROM records WHERE id=? AND uid=?", (rid, u["id"])).fetchone()
    if not r: return redirect(url_for("home"))
    info = enrich(r, u)
    ref_line = f"\n• M-Pesa Ref: {r['mpesa_ref']}" if r["mpesa_ref"] else ""
    msg = (
        f"Payment Receipt from {u['biz']}:\n"
        f"Hello {r['name']} ({u['id_lbl']}: {r['unit_id'] or '-'}), we confirm receipt of your payment:\n"
        f"• Total Billed: KES {info['tot']:,.0f}\n"
        f"• Amount Paid: KES {float(r['paid']):,.0f}{ref_line}\n"
        f"• Balance Remaining: KES {info['bal']:,.0f}\n"
        f"Thank you for your business!"
    )
    phone = "".join(filter(str.isdigit, r["phone"]))
    if phone.startswith("0") and len(phone) == 10: phone = "254" + phone[1:]
    elif len(phone) == 9 and phone[0] in ("7", "1"): phone = "254" + phone
    return redirect("whatsapp://send?" + urlencode({"phone": phone, "text": msg}))


if __name__ == "__main__":
    setup_db()
    app.run(host="0.0.0.0", port=5000, debug=True)

@app.route("/bill/<int:rid>", methods=["POST"])
@guard
def add_bill(rid):
    c = db()
    u = c.execute("SELECT * FROM users WHERE id=?", (session["uid"],)).fetchone()
    r = c.execute("SELECT * FROM records WHERE id=? AND uid=?", (rid, u["id"])).fetchone()
    if r:
        extra = request.form.get("extra", "").strip()
        add_amt = float(extra) if extra else (float(r["c1"]) + float(r["c2"]))
        new_due = r["due"] if extra else next_month_iso(r["due"])
        c.execute("UPDATE records SET c1=c1+?, due=?, reminded_at='' WHERE id=?", (add_amt, new_due, rid))
        c.commit()
        flash(f"Added KES {add_amt:,.0f} bill to {r['name']}!")
    return redirect(url_for("home"))
