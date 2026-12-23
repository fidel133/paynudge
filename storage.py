import os, sqlite3
from datetime import date, timedelta
from urllib.parse import unquote, urlparse
from flask import g

DB_FILE = os.path.join(os.path.dirname(__file__), "paynudge.db")
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()

class PgCursor:
    def __init__(self, cur): self._c = cur
    def fetchone(self):
        r = self._c.fetchone()
        if not r: return None
        cols = [d[0] for d in self._c.description]
        return dict(zip(cols, r))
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
    def execute(self, sql, params=()):
        cur = self._conn.cursor()
        cur.execute(sql.replace("?", "%s"), params)
        return PgCursor(cur)
    def commit(self): self._conn.commit()
    def close(self): self._conn.close()

def db():
    if "db" not in g:
        if DATABASE_URL:
            g.db = PgConn(DATABASE_URL)
        else:
            g.db = sqlite3.connect(DB_FILE)
            g.db.row_factory = sqlite3.Row
    return g.db

def setup_db():
    if DATABASE_URL:
        c = PgConn(DATABASE_URL)
        c.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, biz TEXT NOT NULL, pay_info TEXT DEFAULT '', id_lbl TEXT DEFAULT 'House / Unit', grace_days INTEGER DEFAULT 3, c1_lbl TEXT DEFAULT 'Rent', c2_lbl TEXT DEFAULT 'Water Bill', email TEXT UNIQUE NOT NULL, pw_hash TEXT NOT NULL, plan TEXT DEFAULT 'trial', expires_at TEXT DEFAULT '')")
        c.execute("CREATE TABLE IF NOT EXISTS records (id SERIAL PRIMARY KEY, uid INTEGER NOT NULL, unit_id TEXT, name TEXT NOT NULL, phone TEXT NOT NULL, c1 REAL DEFAULT 0, c2 REAL DEFAULT 0, paid REAL DEFAULT 0, due TEXT NOT NULL, mpesa_ref TEXT DEFAULT '', paid_date TEXT DEFAULT '', reminded_at TEXT DEFAULT '')")
        c.execute("CREATE TABLE IF NOT EXISTS history (id SERIAL PRIMARY KEY, uid INTEGER NOT NULL, period TEXT NOT NULL, unit_id TEXT, name TEXT NOT NULL, c1 REAL, c2 REAL, paid REAL, bal REAL, due TEXT, mpesa_ref TEXT, st TEXT)")
        c.commit(); c.close()
    else:
        conn = sqlite3.connect(DB_FILE)
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, biz TEXT NOT NULL, pay_info TEXT DEFAULT '', id_lbl TEXT DEFAULT 'House / Unit', grace_days INTEGER DEFAULT 3, c1_lbl TEXT DEFAULT 'Rent', c2_lbl TEXT DEFAULT 'Water Bill', email TEXT UNIQUE NOT NULL, pw_hash TEXT NOT NULL, plan TEXT DEFAULT 'trial', expires_at TEXT DEFAULT '');
            CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY AUTOINCREMENT, uid INTEGER NOT NULL, unit_id TEXT, name TEXT NOT NULL, phone TEXT NOT NULL, c1 REAL DEFAULT 0, c2 REAL DEFAULT 0, paid REAL DEFAULT 0, due TEXT NOT NULL, mpesa_ref TEXT DEFAULT '', paid_date TEXT DEFAULT '', reminded_at TEXT DEFAULT '');
            CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY AUTOINCREMENT, uid INTEGER NOT NULL, period TEXT NOT NULL, unit_id TEXT, name TEXT NOT NULL, c1 REAL, c2 REAL, paid REAL, bal REAL, due TEXT, mpesa_ref TEXT, st TEXT);
        """)
        conn.commit(); conn.close()

def ensure_history(): setup_db()

def next_month_iso(iso_str):
    y, m, d = map(int, iso_str.split("-"))
    m += 1
    if m > 12: y, m = y + 1, 1
    last_day = [31, 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return f"{y:04d}-{m:02d}-{min(d, last_day):02d}"

def enrich(r, u):
    due = date.fromisoformat(r["due"])
    cutoff = due + timedelta(days=int(u["grace_days"]))
    today = date.today()
    tot = float(r["c1"]) + float(r["c2"])
    bal = tot - float(r["paid"])
    if bal <= 0: st, badge, pill_bg, pill_fg = "PAID", "PAID", "#dcfce7", "#15803d"
    elif today > cutoff: st, badge, pill_bg, pill_fg = "OVERDUE", f"OVERDUE {(today - cutoff).days}D", "#fee2e2", "#b91c1c"
    elif today > due: st, badge, pill_bg, pill_fg = "UNPAID", f"GRACE ({(cutoff - today).days}D LEFT)", "#fef3c7", "#b45309"
    else: st, badge, pill_bg, pill_fg = "UNPAID", f"DUE IN {(due - today).days} DAYS", "#dbeafe", "#1d4ed8"
    return {**dict(r), "tot": tot, "bal": bal, "st": st, "badge": badge, "pill_bg": pill_bg, "pill_fg": pill_fg}
