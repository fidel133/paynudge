import os, json, hmac, hashlib, urllib.request
from datetime import date, timedelta

PLANS = {
    "trial":    {"name": "30-Day Trial",  "price": 0,    "max_units": 5},
    "lite":     {"name": "Starter (1-6)", "price": 400,  "max_units": 6},
    "standard": {"name": "Growth (7-20)", "price": 900,  "max_units": 20},
    "pro":      {"name": "Business Pro (21-50)", "price": 1500, "max_units": 50},
    "agency":   {"name": "Agency Unlimited",     "price": 2000, "max_units": 999999},
    "expired":  {"name": "Expired",       "price": 0,    "max_units": 0},
}

def get_plan_info(u_row):
    exp_str = u_row["expires_at"] or (date.today() + timedelta(days=30)).isoformat()
    days_left = (date.fromisoformat(exp_str) - date.today()).days
    expired = days_left < 0
    pk = (u_row["plan"] or "trial").lower()
    if expired:
        pk = "expired"
    return pk, PLANS.get(pk, PLANS["trial"]), exp_str, days_left, expired

def paystack_start(email, amount_kes, callback_url, meta):
    sk = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
    if not sk:
        return None, "Paystack key not set"
    payload = json.dumps({
        "email": email, "amount": amount_kes * 100, "currency": "KES",
        "callback_url": callback_url, "metadata": meta
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://paystack.co" + "/transaction/initialize", data=payload,
        headers={"Authorization": f"Bearer {sk}", "Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        res = json.loads(r.read().decode("utf-8"))
    if res.get("status"):
        return res["data"]["authorization_url"], None
    return None, res.get("message", "Init failed")

def paystack_verify(ref):
    sk = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
    if not sk or not ref:
        return None
    req = urllib.request.Request(
        "https://paystack.co" + "/transaction/verify/" + ref,
        headers={"Authorization": f"Bearer {sk}"}
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        res = json.loads(r.read().decode("utf-8"))
    data = res.get("data", {})
    if res.get("status") and data.get("status") == "success":
        return data.get("metadata") or {}
    return None

def valid_sig(raw, sig):
    sk = os.environ.get("PAYSTACK_SECRET_KEY", "").strip()
    if not sk or not sig:
        return False
    digest = hmac.new(sk.encode("utf-8"), raw, hashlib.sha512).hexdigest()
    return hmac.compare_digest(digest, sig)
