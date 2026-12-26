import os, sqlite3
from datetime import date, timedelta
from urllib.parse import unquote, urlparse
from flask import g

DB_FILE = os.path.join(os.path.dirname(__file__), "paynudge.db")
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
_PG_SHARED = None

class PgCursor:
    def __init__(self, cur): self._c = cur
    def fetchone(self):
        r = self._c.fetchone()
        if not r: return None
        return dict(zip([d[0] for d in self._c.description], r))
    def fetchall(self):
        rows = self._c.fetchall()
        if not rows: return []
        cols = [d[0] for d in self._c.description]
        return [dict(zip(cols, r)) for r in rows]

class PgConn:
    def __init__(self, url):
        import pg8000
        u = urlparse(url)
        self._conn = pg8000.connect(user=unquote(u.username), password=unquote(u.password), host=u.hostname, port=u.port or 5432, database=u.path.lstrip("/"), ssl_context=True)
        self._conn.autocommit = True
    def execute(self, sql, params=()):
        cur = self._conn.cursor()
        cur.execute(sql.replace("?", "%s"), params)
        return PgCursor(cur)
    def commit(self): pass
    def close(self): pass

def db():
    global _PG_SHARED
    if "db" not in g:
        if DATABASE_URL:
            try:
                if _PG_SHARED is None: _PG_SHARED = PgConn(DATABASE_URL)
                else: _PG_SHARED.execute("SELECT 1")
            except Exception: _PG_SHARED = PgConn(DATABASE_URL)
            g.db = _PG_SHARED
        else:
            g.db = sqlite3.connect(DB_FILE)
            g.db.row_factory = sqlite3.Row
    return g.db

def setup_db():
    c = PgConn(DATABASE_URL) if DATABASE_URL else sqlite3.connect(DB_FILE)
    if DATABASE_URL:
        c.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, biz TEXT NOT NULL, owner_name TEXT DEFAULT '', pay_info TEXT DEFAULT '', id_lbl TEXT DEFAULT 'House / Unit', grace_days INTEGER DEFAULT 3, c1_lbl TEXT DEFAULT 'Rent', c2_lbl TEXT DEFAULT 'Water Bill', email TEXT UNIQUE NOT NULL, pw_hash TEXT NOT NULL, plan TEXT DEFAULT 'trial', expires_at TEXT DEFAULT '')")
        c.execute("CREATE TABLE IF NOT EXISTS records (id SERIAL PRIMARY KEY, uid INTEGER NOT NULL, unit_id TEXT, name TEXT NOT NULL, phone TEXT NOT NULL, c1 REAL DEFAULT 0, c2 REAL DEFAULT 0, paid REAL DEFAULT 0, due TEXT NOT NULL, freq TEXT DEFAULT 'monthly', mpesa_ref TEXT DEFAULT '', paid_date TEXT DEFAULT '', reminded_at TEXT DEFAULT '')")
        c.execute("CREATE TABLE IF NOT EXISTS history (id SERIAL PRIMARY KEY, uid INTEGER NOT NULL, period TEXT NOT NULL, unit_id TEXT, name TEXT NOT NULL, c1 REAL, c2 REAL, paid REAL, bal REAL, due TEXT, mpesa_ref TEXT, st TEXT)")
        try: c.execute("ALTER TABLE records ADD COLUMN IF NOT EXISTS freq TEXT DEFAULT 'monthly'")
        except Exception: pass
    else:
        c.executescript("""
            CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, biz TEXT NOT NULL, owner_name TEXT DEFAULT '', pay_info TEXT DEFAULT '', id_lbl TEXT DEFAULT 'House / Unit', grace_days INTEGER DEFAULT 3, c1_lbl TEXT DEFAULT 'Rent', c2_lbl TEXT DEFAULT 'Water Bill', email TEXT UNIQUE NOT NULL, pw_hash TEXT NOT NULL, plan TEXT DEFAULT 'trial', expires_at TEXT DEFAULT '');
            CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY AUTOINCREMENT, uid INTEGER NOT NULL, unit_id TEXT, name TEXT NOT NULL, phone TEXT NOT NULL, c1 REAL DEFAULT 0, c2 REAL DEFAULT 0, paid REAL DEFAULT 0, due TEXT NOT NULL, freq TEXT DEFAULT 'monthly', mpesa_ref TEXT DEFAULT '', paid_date TEXT DEFAULT '', reminded_at TEXT DEFAULT '');
            CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY AUTOINCREMENT, uid INTEGER NOT NULL, period TEXT NOT NULL, unit_id TEXT, name TEXT NOT NULL, c1 REAL, c2 REAL, paid REAL, bal REAL, due TEXT, mpesa_ref TEXT, st TEXT);
        """)
        try: c.execute("ALTER TABLE records ADD COLUMN freq TEXT DEFAULT 'monthly'")
        except Exception: pass
    
    for q in ["ALTER TABLE users ADD COLUMN water_rate REAL DEFAULT 200", "ALTER TABLE users ADD COLUMN email_verified INTEGER DEFAULT 1", "ALTER TABLE records ADD COLUMN last_meter REAL DEFAULT 0"]:
        try:
            c.execute(q)
            if DATABASE_URL: c.commit()
        except Exception:
            if DATABASE_URL:
                try: c.conn.rollback()
                except Exception: pass
    pk = "SERIAL PRIMARY KEY" if DATABASE_URL else "INTEGER PRIMARY KEY AUTOINCREMENT"
    c.execute(f"CREATE TABLE IF NOT EXISTS meter_logs (id {pk}, user_id INTEGER, record_id INTEGER, month_label TEXT, prev_reading REAL, curr_reading REAL, units_used REAL, unit_rate REAL, water_bill REAL, base_rent REAL, total_bill REAL)")

    c.commit(); c.close()

def ensure_history(): setup_db()

def add_months(d_obj, n):
    y = d_obj.year + (d_obj.month - 1 + n) // 12
    m = (d_obj.month - 1 + n) % 12 + 1
    last_d = [31, 29 if (y%4==0 and (y%100!=0 or y%400==0)) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return date(y, m, min(d_obj.day, last_d))

def next_month_iso(iso_str):
    return add_months(date.fromisoformat(iso_str), 1).isoformat()

def enrich(r, u):
    due = date.fromisoformat(r["due"])
    freq = dict(r).get("freq") or "monthly"
    today = date.today()
    rate = float(r["c1"]) + float(r["c2"])
    paid = float(r["paid"])
    if freq == "once":
        cycles = 1
        paid_cycles = int(paid // rate) if rate > 0 else 0
        next_due = due
    elif freq == "weekly":
        cycles = max(1, ((today - due).days // 7) + 1) if today >= due else 1
        paid_cycles = int(paid // rate) if rate > 0 else 0
        next_due = due + timedelta(days=7 * max(cycles, paid_cycles))
    else:
        m_diff = (today.year - due.year) * 12 + (today.month - due.month)
        if today.day >= due.day: m_diff += 1
        cycles = max(1, m_diff)
        paid_cycles = int(paid // rate) if rate > 0 else 0
        next_due = add_months(due, max(cycles, paid_cycles))
    tot = rate * cycles
    bal = tot - paid
    overpaid = abs(bal) if bal < -0.01 else 0
    cutoff = due + timedelta(days=int(u["grace_days"]))
    if overpaid > 0:
        st, badge, pill_bg, pill_fg = "PAID", f"OVERPAID +KES {overpaid:,.0f}", "#dcfce7", "#15803d"
    elif bal <= 0.01:
        st, badge, pill_bg, pill_fg = "PAID", "PAID", "#dcfce7", "#15803d"
    elif today > cutoff:
        lbl_unit = "WK" if freq == "weekly" else ("INV" if freq == "once" else "MO")
        st, badge, pill_bg, pill_fg = "OVERDUE", f"OVERDUE {(today - cutoff).days}D ({cycles} {lbl_unit})", "#fee2e2", "#b91c1c"
    elif today > due:
        st, badge, pill_bg, pill_fg = "UNPAID", f"GRACE ({(cutoff - today).days}D LEFT)", "#fef3c7", "#b45309"
    else:
        st, badge, pill_bg, pill_fg = "UNPAID", f"DUE IN {(due - today).days} DAYS", "#dbeafe", "#1d4ed8"
    return {**dict(r), "freq": freq, "tot": tot, "bal": bal, "overpaid": overpaid, "cycles": cycles, "next_due": next_due.isoformat(), "st": st, "badge": badge, "pill_bg": pill_bg, "pill_fg": pill_fg}

def month_ledger(r, u):
    freq = dict(r).get("freq") or "monthly"
    if freq != "monthly": return []
    M_NAMES = ["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"]
    due = date.fromisoformat(r["due"])
    today = date.today()
    rate = float(r["c1"]) + float(r["c2"])
    pool = float(r["paid"])
    grace = int(u["grace_days"])
    if rate <= 0: return []
    start_idx = due.year * 12 + (due.month - 1)
    curr_idx = today.year * 12 + (today.month - 1)
    paid_months = int(pool // rate)
    end_idx = max(curr_idx, start_idx + paid_months - (1 if pool % rate == 0 and paid_months > 0 else 0))
    items = []
    for idx in range(start_idx, end_idx + 1):
        y, m0 = divmod(idx, 12)
        m = m0 + 1
        lbl = f"{M_NAMES[m0]} '{str(y)[2:]}"
        m_due = add_months(due, idx - start_idx)
        if pool >= rate - 0.01:
            items.append({"lbl": lbl, "st": "PAID", "bg": "#dcfce7", "fg": "#15803d"})
            pool -= rate
        elif pool > 0:
            items.append({"lbl": lbl, "st": "PART", "bg": "#fef3c7", "fg": "#b45309"})
            pool = 0
        elif today > m_due + timedelta(days=grace):
            items.append({"lbl": lbl, "st": "OVERDUE", "bg": "#fee2e2", "fg": "#b91c1c"})
        else:
            items.append({"lbl": lbl, "st": "DUE", "bg": "#e2e8f0", "fg": "#475569"})
    return items[-24:]
