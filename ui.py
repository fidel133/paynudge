PAGE = """<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>PayNudge Kenya — Overdue Rent & Credit Balance WhatsApp Tracker</title><meta property="og:title" content="PayNudge Kenya — Overdue Balance & 3-Day Grace WhatsApp Tracker"><meta property="og:description" content="Track unpaid rent, credit sales, and client invoices in Kenya with a 3-day grace period and 1-click WhatsApp reminders & PNG receipts."><meta name="description" content="Track unpaid rent, credit sales, and client invoices with a 3-day grace period and instant WhatsApp payment reminders & PNG receipts.">
<style>
*{box-sizing:border-box}body{font-family:system-ui,-apple-system,sans-serif;background:#eef2f6;margin:0;padding:12px;color:#0f172a}
.app{max-width:540px;margin:auto}
.top{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:10px}
.btn-sm{background:#e2e8f0;color:#0f172a;padding:6px 11px;border-radius:8px;text-decoration:none;font-size:12px;font-weight:600;border:none;cursor:pointer}
.btn-blue{background:#dbeafe;color:#1d4ed8}
.panel{background:#fff;border-radius:12px;padding:12px;margin-bottom:10px;box-shadow:0 1px 4px rgba(0,0,0,.05)}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:10px}
.kpi{background:#fff;padding:10px;border-radius:10px;box-shadow:0 1px 3px rgba(0,0,0,.04)}
.kpi small{font-size:10px;color:#64748b;font-weight:700;text-transform:uppercase}
.kpi b{font-size:15px;display:block;margin-top:2px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
input,select{width:100%;padding:9px 10px;border:1px solid #cbd5e1;border-radius:8px;font-size:14px;background:#fff}
.btn-dark{width:100%;background:#0f172a;color:#fff;padding:11px;border:none;border-radius:9px;font-weight:700;font-size:14px;margin-top:8px;cursor:pointer}
.tabs{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:10px 0}
.tab{text-align:center;padding:8px 4px;background:#fff;border-radius:8px;text-decoration:none;color:#334155;font-size:12px;font-weight:700}
.tab.on{background:#0f172a;color:#fff}
.rec{background:#fff;border-radius:12px;padding:12px;margin-bottom:10px;display:grid;grid-template-columns:1.25fr 1fr;gap:10px;border-left:4px solid #3b82f6;box-shadow:0 1px 4px rgba(0,0,0,.05)}
.unit-tag{background:#0f172a;color:#fff;padding:2px 7px;border-radius:5px;font-size:11px;font-weight:700}
.pill{display:inline-block;padding:3px 8px;border-radius:99px;font-size:10px;font-weight:800;margin-top:6px}
.wa-btn{display:block;text-align:center;background:#16a34a;color:#fff;padding:8px;border-radius:8px;text-decoration:none;font-weight:700;font-size:13px;margin-bottom:5px}
.mini-in{padding:6px 8px;font-size:12px;margin-bottom:4px}
.links{display:grid;grid-template-columns:1fr 1fr;gap:5px;margin-top:6px}
.links a{background:#f1f5f9;padding:5px 4px;border-radius:6px;text-align:center;font-size:11px;text-decoration:none;font-weight:600}
@media (min-width:820px){
  body{padding:24px;font-size:16px}
  .app{max-width:1380px}
  .panel{padding:18px}
  .kpis{gap:14px}
  .kpi{padding:16px}
  .kpi small{font-size:12px}
  .kpi b{font-size:22px}
  input,select{padding:12px 14px;font-size:15px}
  .btn-dark{padding:13px;font-size:15px}
  .btn-sm{padding:8px 14px;font-size:13px}
  .tabs{gap:10px}
  .tab{padding:11px;font-size:14px}
  .cards-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .rec{margin-bottom:0;padding:16px}
}
@media print{.no-print{display:none!important}}
</style><meta name="google-site-verification" content="ToVep0g10BfMC0-LKR4HUpZ0Z0z7pxVD-mmF8qKEU8c" /><link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns=%27http://w3.org viewBox=%270 0 64 64%27%3E%3Crect width=%2764%27 height=%2764%27 rx=%2716%27 fill=%27%230f172a%27/%3E%3Ctext x=%2715%27 y=%2745%27 font-family=%27system-ui,sans-serif%27 font-weight=%27900%27 font-size=%2736%27 fill=%27%23ffffff%27%3EP%3C/text%3E%3Ccircle cx=%2747%27 cy=%2744%27 r=%2711%27 fill=%27%2316a34a%27/%3E%3Cpath d=%27M42 44l3.5 3.5L52 40.5%27 stroke=%27%23ffffff%27 stroke-width=%273%27 fill=%27none%27 stroke-linecap=%27round%27 stroke-linejoin=%27round%27/%3E%3C/svg%3E"><link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns=%27http://w3.org viewBox=%270 0 64 64%27%3E%3Crect width=%2764%27 height=%2764%27 rx=%2716%27 fill=%27%230f172a%27/%3E%3Ctext x=%2715%27 y=%2745%27 font-family=%27system-ui,sans-serif%27 font-weight=%27900%27 font-size=%2736%27 fill=%27%23ffffff%27%3EP%3C/text%3E%3Ccircle cx=%2747%27 cy=%2744%27 r=%2711%27 fill=%27%2316a34a%27/%3E%3Cpath d=%27M42 44l3.5 3.5L52 40.5%27 stroke=%27%23ffffff%27 stroke-width=%273%27 fill=%27none%27 stroke-linecap=%27round%27 stroke-linejoin=%27round%27/%3E%3C/svg%3E"><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#0f172a"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"></head><body><div class="app">
{% with ms = get_flashed_messages() %}{% for m in ms %}<div class="panel" style="background:#fee2e2;color:#991b1b">{{ m }}</div>{% endfor %}{% endwith %}
{{ content|safe }}<footer style="text-align:center;font-size:12px;color:#64748b;margin:24px 0 12px;padding-top:14px;border-top:1px solid #e2e8f0">
  <div>© <span id="yr">2026</span> <b>PayNudge Kenya</b>. All rights reserved. • <a href="#legal" onclick="var b=document.getElementById('legal-box');b.style.display=b.style.display==='none'?'block':'none';return false;" style="color:#475569;text-decoration:underline">Terms, Privacy &amp; Support</a></div>
  <script>document.getElementById("yr").textContent=new Date().getFullYear();</script>
  <div id="legal-box" style="display:none;text-align:left;background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:14px;margin-top:10px;font-size:11px;line-height:1.6;color:#334155">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
      <b style="font-size:12px;color:#0f172a">Terms of Service, Privacy Policy &amp; Disclaimer</b>
      <a href="#close" onclick="document.getElementById('legal-box').style.display='none';return false;" style="color:#64748b;text-decoration:none;font-weight:bold">✕ Close</a>
    </div>
    <p style="margin:4px 0"><b>1. Service &amp; Fair Use:</b> PayNudge Kenya provides billing tracking, payment ledger management, and WhatsApp reminder tools. Business owners are responsible for the accuracy of their records and ensuring customer consent before sending messages.</p>
    <p style="margin:4px 0"><b>2. Data Privacy (Kenya Data Protection Act, 2019):</b> Business and customer records are stored securely in encrypted cloud databases solely to operate your account. We never sell, rent, or trade your data to third parties. You may edit or delete your customer records at any time.</p>
    <p style="margin:4px 0"><b>3. Subscriptions &amp; Billing:</b> New accounts include a 30-day free trial. Paid plans (Starter KES 400, Lite KES 900, Standard KES 1,500, and Pro/Agency KES 2,000) are billed per 30-day cycle via M-Pesa / Paystack. Fees are non-refundable once a billing cycle begins.</p>
    <p style="margin:4px 0"><b>4. Third-Party Services &amp; Liability:</b> PayNudge Kenya integrates with WhatsApp and mobile payment references for convenience and is not affiliated with Meta Platforms, Inc. or Safaricom PLC. Service is provided "as is" without liability for indirect loss or network outages.</p>
    <p style="margin:6px 0 0;padding-top:6px;border-top:1px solid #e2e8f0;color:#475569"><b>Support &amp; Data Requests:</b> Need help or account deletion? Contact us at <a href="mailto:fnorvine@gmail.com" style="color:#0284c7">fnorvine@gmail.com</a>.</p>
  </div>
</footer>
</div></body></html>"""

REG_UI = """<div class="panel"><h2>Create Business Account</h2><form method="post">
<p><input name="owner_name" placeholder="Your Full Name" required></p><p><input name="biz" placeholder="Business Name (e.g. Emolga)" required></p>
<p><select name="niche" required><option value="" disabled selected>-- Select Business Niche --</option>{opts}</select></p>
<p><input name="pay_info" placeholder="Where Payment Is Made (e.g. Paybill: 60400800)"></p>
<p><input type="email" name="email" placeholder="Email Address" required></p>
<p><div style="position:relative;display:flex;align-items:center"><input type="password" name="pw" minlength="6" placeholder="Password" required><button type="button" onclick="const i=this.previousElementSibling;const show=i.type==='password';i.type=show?'text':'password';this.textContent=show?'🙈':'👁️';" style="position:absolute;right:10px;background:none;border:none;cursor:pointer;font-size:16px;padding:0;line-height:1" title="Show/Hide Password">👁️</button></div></p>
<button class="btn-dark">Create Account</button></form><p><a href="/login">Already have an account? Sign in</a></p></div>"""

LOG_UI = """<div class="panel"><h2>Sign In</h2><form method="post">
<p><input type="text" name="email" placeholder="Username or Email" required></p>
<p><div style="position:relative;display:flex;align-items:center"><input type="password" name="pw" placeholder="Password" required><button type="button" onclick="const i=this.previousElementSibling;const show=i.type==='password';i.type=show?'text':'password';this.textContent=show?'🙈':'👁️';" style="position:absolute;right:10px;background:none;border:none;cursor:pointer;font-size:16px;padding:0;line-height:1" title="Show/Hide Password">👁️</button></div></p>
<button class="btn-dark" style="color:#fff">Log In</button></form><p><a href="/register">Create Business Account</a> · <a href="/reset-pw">Forgot Password?</a></p></div>"""

DASH_UI = """<div class="top" style="align-items:center">
  <div>
    <h2 style="margin:0">{{ u.biz }}</h2>
    <small style="color:#64748b">{{ u.pay_info }} • Overdue after {{ u.grace_days }}d</small>
  </div>
  <div style="display:flex;gap:6px;align-items:center">
    {% if u.id == 1 or 'emolga' in ((u.email or '')|lower) or u.is_admin %}<a class="btn-sm" style="background:#fef3c7;color:#92400e;font-weight:700;padding:8px 10px" href="/admin">Admin</a>{% endif %}
    {% if (u.email or "")|lower == "fnorvine@gmail.com" %}<a class="btn-sm" style="background:#fef3c7;color:#92400e;font-weight:700;padding:8px 10px" href="/admin">Admin</a>{% endif %}<button type="button" onclick="var d=document.getElementById('app-menu-drawer');d.style.display=(d.style.display==='none'?'block':'none');" style="background:#0f172a;color:#fff;border:none;border-radius:8px;padding:8px 12px;font-weight:700;font-size:13px;cursor:pointer">☰ Menu</button>
  </div>
</div>

<div id="app-menu-drawer" style="display:none;background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:12px;margin-bottom:12px">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
    <strong style="font-size:13px;color:#0f172a">Menu, Plans & Property Exports</strong>
    <button type="button" onclick="document.getElementById('app-menu-drawer').style.display='none'" style="background:none;border:none;font-size:16px;font-weight:700;color:#64748b;cursor:pointer">✕</button>
  </div>
  <div id="menu-pro-slot"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin-bottom:10px">
    {% if u.id == 1 or u.is_admin or "emolga" in ((u.email or "")|lower) %}<a class="btn-sm" style="text-align:center;padding:8px;background:#fef3c7;color:#92400e" href="/admin">🛡️ Admin</a>{% endif %}<a class="btn-sm" href="/history">📅 Past Months</a>
    <a class="btn-sm btn-blue" style="text-align:center;padding:8px" href="/export/all">📊 All Report</a>
    <a class="btn-sm" style="text-align:center;padding:8px;background:#fee2e2;color:#991b1b" href="/logout">🚪 Logout</a>
  </div>
  <details class="panel"><summary style="font-weight:700;font-size:13px;cursor:pointer">Business Settings, Password & Monthly Reset</summary>
<form method="post" action="/settings" style="margin-top:10px">
<select onchange="if(this.value){var p=this.value.split('|');var f=this.form;f.id_lbl.value=p[0];f.c1_lbl.value=p[1];f.c2_lbl.value=p[2];}" style="width:100%;padding:8px;margin-bottom:8px;border-radius:8px;border:1px solid #cbd5e1;font-size:13px;background:#f8fafc">
  <option value="">⚡ Switch Business Niche Preset...</option>
  <option value="House / Unit No|Rent|Water / Garbage">🏠 Landlord / Rentals (Rent & Water)</option>
  <option value="Phone / Customer|Goods / Items|Delivery / Balance">🛒 Duka / Retail Credit (Goods & Delivery)</option>
  <option value="Invoice / Job No|Service Fee|Materials / Extra">💼 Freelancer / Agency (Service & Materials)</option>
  <option value="Student / Member ID|Tuition / Fee|Books / Uniform">🎓 School / Gym / Chama (Fees & Extras)</option>
</select><div class="grid2">
<input name="biz" value="{{ u.biz }}" placeholder="Business Name"><input name="pay_info" value="{{ u.pay_info }}" placeholder="Where Payment Is Made">
<input name="id_lbl" value="{{ u.id_lbl }}" placeholder="ID Label"><input name="grace_days" type="number" value="{{ u.grace_days }}" placeholder="Grace Days">
<input name="c1_lbl" value="{{ u.c1_lbl }}" placeholder="Charge 1"><input name="c2_lbl" value="{{ u.c2_lbl }}" placeholder="Charge 2"></div>
<div style="position:relative;display:flex;align-items:center"><input name="new_pw" type="password" placeholder="New Password (Leave blank to keep)" style="margin-top:8px"><button type="button" onclick="const i=this.previousElementSibling;const show=i.type==='password';i.type=show?'text':'password';this.textContent=show?'🙈':'👁️';" style="position:absolute;right:10px;background:none;border:none;cursor:pointer;font-size:16px;padding:0;line-height:1" title="Show/Hide Password">👁️</button></div>
<button class="btn-sm" style="width:100%;margin-top:8px;padding:9px">Save Changes</button></form>
<form method="post" action="/reset-month"><button class="btn-sm" style="width:100%;margin-top:6px;padding:9px;background:#fef3c7;color:#92400e">Archive & Roll Over to Next Month</button></form>
<form method="post" action="/delete-account" onsubmit="return confirm('Permanently delete your account and ALL tenant/meter records? This cannot be undone.')" style="margin-top:14px;padding-top:12px;border-top:1px solid #fecaca">
  <div style="font-size:12px;font-weight:700;color:#b91c1c;margin-bottom:6px">Danger Zone: Permanent Account Deletion</div>
  <input type="password" name="confirm_pw" placeholder="Enter password to permanently delete account" required style="width:100%;padding:8px;margin-bottom:8px;border-radius:8px;border:1px solid #fca5a5;font-size:13px">
  <button type="submit" style="width:100%;padding:9px;background:#dc2626;color:#fff;border:none;border-radius:8px;font-weight:700;font-size:13px;cursor:pointer">Permanently Delete My Account</button>
</form></details>
</div>
<script>
(function(){
  var pb = document.getElementById('pro-box-wrap');
  var slot = document.getElementById('menu-pro-slot');
  if (pb && slot) { slot.appendChild(pb); }
})();
</script>
{% if next_over %}<div class="panel" style="background:#fef2f2;border:1px solid #fecaca;padding:10px 12px"><div style="display:flex;justify-content:space-between;align-items:center"><b style="color:#b91c1c">Action Needed: {{ over_cnt }} Overdue</b><span id="q-stat" style="font-size:11px;font-weight:700;color:#991b1b"></span></div><small id="q-info">{{ next_over.name }} (KES {{ "{:,.0f}".format(next_over.bal) }})</small><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px"><a id="q-btn" class="wa-btn" style="background:#dc2626;margin:0" href="/wa/{{ next_over.id }}">Send WhatsApp (1/{{ over_cnt }})</a><button type="button" onclick="nextQueue()" class="btn-sm" style="background:#fff;border:1px solid #fca5a5;color:#b91c1c;padding:8px">Skip to Next &rarr;</button></div></div>
<script>
const OVER_Q = [{% for r in recs if r.is_over %}{id:{{ r.id }},name:{{ r.name|tojson }},bal:{{ r.bal }}},{% endfor %}];
let qIdx = 0;
function renderQ(){
  if(!OVER_Q.length) return;
  const item = OVER_Q[qIdx % OVER_Q.length];
  document.getElementById("q-stat").textContent = "Queue: " + ((qIdx % OVER_Q.length)+1) + " of " + OVER_Q.length;
  document.getElementById("q-info").textContent = item.name + " (KES " + Number(item.bal).toLocaleString() + ")";
  const btn = document.getElementById("q-btn");
  btn.href = "/wa/" + item.id;
  btn.textContent = "Send WhatsApp (" + ((qIdx % OVER_Q.length)+1) + "/" + OVER_Q.length + ")";
}
function nextQueue(){ qIdx++; renderQ(); }
document.getElementById("q-btn")?.addEventListener("click", ()=>{ setTimeout(nextQueue, 600); });
</script>{% endif %}
<div class="kpis"><div class="kpi"><small>Unpaid Bal</small><b style="color:#dc2626">KES {{ "{:,.0f}".format(unpaid_tot) }}</b></div>
<div class="kpi"><small>Overdue</small><b style="color:#d97706">{{ over_cnt }} Clients</b></div>
<div class="kpi"><small>Collected</small><b style="color:#16a34a">KES {{ "{:,.0f}".format(coll_tot) }}</b></div></div>
{% if due_soon %}<div class="panel" style="background:#fffbeb;border:1px solid #fde68a;padding:10px 12px"><div style="display:flex;justify-content:space-between;align-items:center"><b style="color:#b45309">Due Soon (Next 3 Days): {{ due_soon|length }}</b><span style="font-size:11px;color:#92400e;font-weight:700">Upcoming</span></div><small style="color:#78350f">{{ due_soon[0].name }} &mdash; KES {{ "{:,.0f}".format(due_soon[0].bal) }} ({{ "Due Today" if due_soon[0].due_in == 0 else "in " ~ due_soon[0].due_in ~ "d" }})</small><a class="wa-btn" style="background:#d97706;margin-top:6px" href="/wa/{{ due_soon[0].id }}">Send Friendly Nudge</a></div>{% endif %}
<div class="panel"><form method="post"><div class="grid2">
<input name="unit_id" placeholder="{{ u.id_lbl }}"><input name="name" placeholder="Client / Tenant Name" required>
<input name="phone" placeholder="WhatsApp (07... or 254)" required><input name="due" type="date" required>
<input name="c1" type="number" step="1" placeholder="{{ u.c1_lbl }} (KES)" required><input name="c2" type="number" step="1" placeholder="{{ u.c2_lbl }} (KES)"></div><select name="freq" style="margin-top:8px"><option value="monthly">Billing Cycle: Monthly (Auto-accumulates)</option><option value="weekly">Billing Cycle: Weekly (Auto-accumulates)</option><option value="once">Billing Cycle: One-Time Invoice / Credit</option></select>
<button class="btn-dark">+ Add Record</button></form></div>
<div class="panel"><form method="POST"><input type="hidden" name="action" value="bulk_meters"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;flex-wrap:wrap;gap:6px"><strong style="font-size:14px">💧 12-Month Water & Rent Sheet</strong><div style="display:flex;align-items:center;gap:6px"><a href="/meters-csv" class="btn-sm" style="background:#dcfce7;color:#166534;font-weight:700;text-decoration:none">📥 Export Excel</a><span style="font-size:12px;color:#64748b">KES/Unit:</span><input type="number" name="water_rate" value="{{ m_rate|int }}" style="width:68px;padding:4px 6px;margin:0;font-size:12px"></div></div><div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:11px;text-align:center"><thead><tr style="background:#0f172a;color:#fff"><th style="text-align:left;padding:6px;position:sticky;left:0;background:#0f172a">House / Name</th><th style="padding:6px">Rent</th><th style="padding:6px;background:#1e293b">Prev</th>{% for mo in mos %}<th style="padding:6px">{{ mo }}</th>{% endfor %}</tr></thead><tbody>{% if not m_recs %}<tr><td colspan="15" style="padding:14px;color:#64748b">Add your houses/tenants above first, then enter meter readings across Jan–Dec here.</td></tr>{% endif %}{% for r in m_recs %}<tr class="xl-row" data-rent="{{ r['c1'] }}" data-rate="{{ m_rate }}" style="border-bottom:1px solid #e2e8f0"><td style="text-align:left;padding:6px;font-weight:700;white-space:nowrap;position:sticky;left:0;background:#fff">{{ r['unit_id'] }} {{ r['name'] }}</td><td style="padding:6px">{{ "{:,.0f}".format(r['c1']) }}</td><td style="padding:4px;background:#f8fafc"><input type="number" step="0.1" name="st_{{ r['id'] }}" value="{{ m_starts.get(r['id'], 0) }}" class="xl-st" style="width:54px;padding:4px;text-align:center;font-size:11px;margin:0"></td>{% for mo in mos %}{% set cell = m_matrix.get(r['id'], {}).get(mo) %}<td style="padding:4px"><input type="number" step="0.1" name="m_{{ r['id'] }}_{{ mo }}" value="{{ cell['r']|int if cell else '' }}" placeholder="-" class="xl-mo" style="width:54px;padding:4px;text-align:center;font-size:11px;margin:0"><div class="xl-tot" style="font-size:10px;font-weight:700;color:#0369a1;margin-top:2px;white-space:nowrap">{{ "{:,.0f}".format(cell['t']) if cell else '' }}</div></td>{% endfor %}</tr>{% endfor %}</tbody></table></div><button type="submit" class="btn-dark" style="margin-top:10px;padding:10px">✅ Calculate & Save All 12 Months</button></form></div><script>document.querySelectorAll(".xl-row").forEach(row=>{const rent=parseFloat(row.dataset.rent)||0,rate=parseFloat(row.dataset.rate)||200,st=row.querySelector(".xl-st"),ins=row.querySelectorAll(".xl-mo"),tots=row.querySelectorAll(".xl-tot");function calc(){let p=parseFloat(st.value);ins.forEach((inp,i)=>{const v=parseFloat(inp.value);if(!isNaN(v)&&!isNaN(p)){const u=Math.max(0,v-p);tots[i].textContent=u+"u | "+(rent+u*rate).toLocaleString();p=v}else{tots[i].textContent=""}})}st.addEventListener("input",calc);ins.forEach(i=>i.addEventListener("input",calc));calc()});</script><form method="get"><input name="tab" type="hidden" value="{{ tab }}"><input name="q" value="{{ q }}" placeholder="Search by name, {{ u.id_lbl }} or M-Pesa code..."></form>
<div class="tabs">{% for k, lbl in [('all','All'),('overdue','Overdue'),('unpaid','Unpaid'),('paid','Paid')] %}
<a class="tab {{ 'on' if tab==k else '' }}" href="/?tab={{ k }}&q={{ q }}">{{ lbl }}</a>{% endfor %}</div>
<div class="cards-grid">{% for r in recs %}<div class="rec"><div><div><span class="unit-tag" style="white-space:nowrap">{{ r.unit_id or '-' }}</span> <b>{{ r.name }}</b></div>
<div style="font-size:12px;color:#475569;margin:4px 0">{{ u.c1_lbl }}: <b>{{ "{:,.0f}".format(r.c1) }}</b> + {{ u.c2_lbl }}: <b>{{ "{:,.0f}".format(r.c2) }}</b> • Paid: <span style="color:#16a34a">{{ "{:,.0f}".format(r.paid) }}</span></div>
<div style="font-size:13px">{% if r.overpaid > 0 %}<span style="color:#15803d">Overpaid by: <b>KES {{ "{:,.0f}".format(r.overpaid) }}</b></span>{% else %}Balance: <b>KES {{ "{:,.0f}".format(r.bal) }}</b>{% endif %} <small>({{ r.freq|upper }} • Next Due: {{ r.next_due }})</small></div>
{% if r.mtr %}<div style="font-size:12px;color:#0f766e;margin-top:4px">Water Meter ({{ r.mtr }})</div>{% endif %}{% if r.mpesa_ref %}<div style="font-size:11px;color:#0284c7">Ref: {{ r.mpesa_ref }} ({{ r.paid_date }})</div>{% endif %}
{% if r.months %}<div style="display:flex;flex-wrap:wrap;gap:4px;margin-top:6px">{% for m in r.months %}<span style="background:{{ m.bg }};color:{{ m.fg }};padding:2px 6px;border-radius:5px;font-size:10px;font-weight:800">{{ m.lbl }}: {{ m.st }}</span>{% endfor %}</div>{% endif %}
<span class="pill" style="background:{{ r.pill_bg }};color:{{ r.pill_fg }}">{{ r.badge }}</span>
{% if r.reminded_at %}<div style="font-size:10px;color:#16a34a;margin-top:3px">✓ Reminded {{ r.reminded_at }}</div>{% endif %}</div>
<div><a class="wa-btn" href="/wa/{{ r.id }}">WhatsApp</a>
<form method="post" action="/pay/{{ r.id }}"><input class="mini-in" name="amt" type="number" step="1" placeholder="Amt (blank=full)">
<input class="mini-in" name="ref" placeholder="M-Pesa Code or Paste SMS" oninput="parseMpesa(this)"><button class="btn-dark" style="margin:0;padding:7px;font-size:12px">Record Pay</button></form>
<div class="links">{% if r.paid > 0 %}<a href="/rcpt/{{ r.id }}" style="color:#16a34a">Receipt</a>{% endif %}<a href="/edit/{{ r.id }}" style="color:#4f46e5">Edit</a><a href="/export/{{ r.id }}" style="color:#0284c7">Statement</a><a href="/del/{{ r.id }}" style="color:#dc2626">Delete</a></div></div></div>
{% else %}<div class="panel" style="grid-column:1/-1">No records found.</div>{% endfor %}</div><script>function filterAdm(){var q=(document.getElementById("admQ").value||"").trim().toLowerCase(),n=0;document.querySelectorAll(".adm-card").forEach(function(c){var ok=!q||c.dataset.q.indexOf(q)!==-1;c.style.display=ok?"":"none";if(ok)n++;});var el=document.getElementById("admCnt");if(el)el.textContent=n;}</script>"""

EXP_UI = """<div class="top no-print" style="gap:6px">
  <button id="img-btn" onclick="saveImg()" class="btn-dark" style="margin:0;padding:8px;background:#16a34a">Save Receipt Image</button>
  <button onclick="window.print()" class="btn-dark" style="margin:0;padding:8px">Print / PDF</button>
  {% if recs|length == 1 and target not in ["all", "group"] %}<a href="/rcpt/{{ recs[0].id }}" class="btn-sm" style="background:#16a34a;color:#fff;padding:9px 12px">WhatsApp Receipt</a>{% endif %}<a href="/export/{{ target }}?fmt=csv{% if grp_name %}&grp={{ grp_name|urlencode }}{% endif %}" class="btn-sm" style="padding:9px 12px">Excel / CSV</a>
  <a href="/" class="btn-sm" style="padding:9px 12px">Back</a>
</div>
<div class="panel" style="background:#fff">
  <div class="top"><div><h2 style="margin:0">{{ u.biz }}</h2><small>{{ u.pay_info }}</small></div>
  <div style="text-align:right"><b>Statement: {{ title }}</b><br><small>{{ today }}</small></div></div><hr>
  {% for r in recs %}<div class="panel" style="border:1px solid #e2e8f0;box-shadow:none">
    <div class="top"><div><span class="unit-tag" style="white-space:nowrap">{{ r.unit_id or '-' }}</span> <b>{{ r.name }}</b><br><small>Phone: {{ r.phone }} • Due: {{ r.due }}</small></div><b style="color:{{ r.pill_fg }}">{{ r.st }}</b></div>
    <div class="grid2" style="font-size:13px;margin-top:6px"><div>{{ u.c1_lbl }}: KES {{ "{:,.0f}".format(r.c1) }}</div><div>{{ u.c2_lbl }}: KES {{ "{:,.0f}".format(r.c2) }}</div>
    <div>Paid: <span style="color:#16a34a">KES {{ "{:,.0f}".format(r.paid) }}</span></div><div>Balance: <b style="color:#dc2626">KES {{ "{:,.0f}".format(r.bal) }}</b></div></div>
    {% if r.mtr %}<div style="font-size:12px;color:#0f766e;margin-top:4px">Water Meter ({{ r.mtr }})</div>{% endif %}{% if r.mpesa_ref %}<div style="font-size:12px;color:#0284c7;margin-top:4px">Payment Ref: {{ r.mpesa_ref }} ({{ r.paid_date }})</div>{% endif %}
  </div>{% endfor %}
  <div class="top" style="margin-top:8px"><span>Collected: <b style="color:#16a34a">KES {{ "{:,.0f}".format(coll) }}</b></span><span>Balance Due: <b style="color:#dc2626">KES {{ "{:,.0f}".format(due_tot) }}</b></span></div>
</div>
<script>
const DATA = {biz:{{ u.biz|tojson }},pay:{{ u.pay_info|tojson }},title:{{ title|tojson }},today:{{ today|tojson }},c1:{{ u.c1_lbl|tojson }},c2:{{ u.c2_lbl|tojson }},coll:"{{ "{:,.0f}".format(coll) }}",due:"{{ "{:,.0f}".format(due_tot) }}",rows:[{% for r in recs %}{u:{{ (r.unit_id or "-")|tojson }},n:{{ r.name|tojson }},d:{{ r.due|tojson }},c1:"{{ "{:,.0f}".format(r.c1) }}",c2:"{{ "{:,.0f}".format(r.c2) }}",p:"{{ "{:,.0f}".format(r.paid) }}",b:"{{ "{:,.0f}".format(r.bal) }}",ref:{{ r.mpesa_ref|tojson }},st:{{ r.st|tojson }}},{% endfor %}]};
function saveImg(){const cv=document.createElement("canvas"),ctx=cv.getContext("2d");cv.width=720;cv.height=240+DATA.rows.length*155;ctx.fillStyle="#fff";ctx.fillRect(0,0,cv.width,cv.height);ctx.fillStyle="#0f172a";ctx.font="bold 28px sans-serif";ctx.fillText(DATA.biz,32,52);ctx.fillStyle="#64748b";ctx.font="18px sans-serif";ctx.fillText(DATA.pay||"Official Statement",32,80);ctx.textAlign="right";ctx.fillStyle="#0f172a";ctx.font="bold 20px sans-serif";ctx.fillText("Statement: "+DATA.title,688,52);ctx.fillStyle="#64748b";ctx.font="17px sans-serif";ctx.fillText(DATA.today,688,80);ctx.textAlign="left";ctx.strokeStyle="#e2e8f0";ctx.beginPath();ctx.moveTo(32,102);ctx.lineTo(688,102);ctx.stroke();let y=125;DATA.rows.forEach(r=>{ctx.strokeStyle="#cbd5e1";ctx.strokeRect(32,y,656,135);ctx.fillStyle="#0f172a";ctx.font="bold 21px sans-serif";ctx.fillText("["+r.u+"] "+r.n,48,y+34);ctx.textAlign="right";ctx.fillStyle=r.st==="PAID"?"#16a34a":"#dc2626";ctx.fillText(r.st,670,y+34);ctx.textAlign="left";ctx.fillStyle="#334155";ctx.font="18px sans-serif";ctx.fillText(DATA.c1+": KES "+r.c1+"   |   "+DATA.c2+": KES "+r.c2,48,y+68);ctx.fillText("Paid: KES "+r.p+"   |   Balance: KES "+r.b+" (Due "+r.d+")",48,y+98);if(r.ref){ctx.fillStyle="#0284c7";ctx.font="16px sans-serif";ctx.fillText("Payment Ref: "+r.ref,48,y+122);}y+=155;});ctx.fillStyle="#16a34a";ctx.font="bold 22px sans-serif";ctx.fillText("Collected: KES "+DATA.coll,32,y+35);ctx.textAlign="right";ctx.fillStyle="#dc2626";ctx.fillText("Balance Due: KES "+DATA.due,688,y+35);const a=document.createElement("a");a.download=DATA.title.replace(/\s+/g,"_")+"_receipt.png";a.href=cv.toDataURL("image/png");a.click();}
</script>"""

EDIT_UI = """<div class="panel"><div class="top"><h3 style="margin:0">Edit Record</h3><a href="/" class="btn-sm">Cancel</a></div>
<form method="post" style="margin-top:10px"><div class="grid2">
<div><small>{{ u.id_lbl }}</small><input name="unit_id" value="{{ r.unit_id or '' }}"></div>
<div><small>Client / Tenant Name</small><input name="name" value="{{ r.name }}" required></div>
<div><small>WhatsApp Phone</small><input name="phone" value="{{ r.phone }}" required></div>
<div><small>Due Date</small><input name="due" type="date" value="{{ r.due }}" required></div>
<div><small>{{ u.c1_lbl }}</small><input name="c1" type="number" step="1" value="{{ r.c1|int }}" required></div>
<div><small>{{ u.c2_lbl }}</small><input name="c2" type="number" step="1" value="{{ r.c2|int }}"></div>
<div><small>Total Paid</small><input name="paid" type="number" step="1" value="{{ r.paid|int }}"></div>
<div><small>M-Pesa Code</small><input name="mpesa_ref" value="{{ r.mpesa_ref or '' }}"></div>
</div><button class="btn-dark">Save Updates</button></form></div>"""


ADMIN_UI = """<div class="panel"><div class="top"><h2 style="margin:0">Admin: Businesses (<span id="admCnt">{{ all_users|length }}</span>)</h2><a href="/" class="btn-sm">Back</a></div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:10px 0"><div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:8px;text-align:center"><div style="font-size:10px;color:#64748b;font-weight:700">TOTAL</div><div style="font-size:16px;font-weight:800">{{ all_users|length }}</div></div><div style="background:#f0fdf4;border:1px solid #bbf7d0;border-radius:8px;padding:8px;text-align:center"><div style="font-size:10px;color:#15803d;font-weight:700">ACTIVE</div><div style="font-size:16px;font-weight:800;color:#16a34a">{{ all_users|selectattr("expires_at", "ge", today)|list|length }}</div></div><div style="background:#fef2f2;border:1px solid #fecaca;border-radius:8px;padding:8px;text-align:center"><div style="font-size:10px;color:#b91c1c;font-weight:700">EXPIRED</div><div style="font-size:16px;font-weight:800;color:#dc2626">{{ all_users|selectattr("expires_at", "lt", today)|list|length }}</div></div></div><div style="display:flex;gap:8px;margin:10px 0 12px"><input id="admQ" type="search" placeholder="Search business name or email..." oninput="filterAdm()" onkeydown="if(event.key==='Enter'){event.preventDefault();filterAdm();}" style="flex:1;margin:0"><button type="button" class="btn-dark" onclick="filterAdm()" style="width:auto;padding:10px 14px;margin:0">Search</button></div><hr>
{% for b in all_users %}<div class="panel adm-card" data-q="{{ (b.biz ~ ' ' ~ b.email)|lower }}" style="border:1px solid #e2e8f0"><div class="top"><div><b>{{ b.biz }}</b> <span class="unit-tag" style="white-space:nowrap" style="background:{{ '#16a34a' if b.expires_at >= today else '#dc2626' }}">EXP: {{ b.expires_at }}</span><br><small>{{ b.email }} • {{ b.cnt }} records</small></div>
</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:8px;text-align:center"><a class="btn-sm" style="background:#dcfce7;color:#15803d;padding:6px 0" href="/admin/renew_plan/{{ b.id }}/lite?key={{ key }}">+400</a><a class="btn-sm" style="background:#dbeafe;color:#1d4ed8;padding:6px 0" href="/admin/renew_plan/{{ b.id }}/standard?key={{ key }}">+900</a><a class="btn-sm" style="background:#fef3c7;color:#b45309;padding:6px 0" href="/admin/renew_plan/{{ b.id }}/pro?key={{ key }}">+1500</a><a class="btn-sm" style="background:#f3e8ff;color:#6b21a8;padding:6px 0" href="/admin/renew_plan/{{ b.id }}/agency?key={{ key }}">+2000</a></div></div>{% endfor %}</div><script>function filterAdm(){var q=(document.getElementById("admQ").value||"").trim().toLowerCase(),n=0;document.querySelectorAll(".adm-card").forEach(function(c){var ok=!q||c.dataset.q.indexOf(q)!==-1;c.style.display=ok?"":"none";if(ok)n++;});var el=document.getElementById("admCnt");if(el)el.textContent=n;}</script>"""

HIST_UI = """<div class="panel"><div class="top"><h2 style="margin:0">Archived Past Months</h2><a href="/" class="btn-sm">Back</a></div><hr>
{% for h in rows %}<div class="panel" style="border:1px solid #e2e8f0;margin-bottom:8px">
<div class="top"><div><span class="unit-tag" style="white-space:nowrap">{{ h.period }}</span> <b>{{ h.name }}</b> ({{ h.unit_id or '-' }})</div><b style="color:{{ '#16a34a' if h.st=='PAID' else '#dc2626' }}">{{ h.st }}</b></div>
<div style="font-size:12px;color:#475569;margin-top:4px">Billed: KES {{ "{:,.0f}".format(h.c1 + h.c2) }} • Paid: <b style="color:#16a34a">KES {{ "{:,.0f}".format(h.paid) }}</b> • Unpaid: <b style="color:#dc2626">KES {{ "{:,.0f}".format(h.bal) }}</b>{% if h.mpesa_ref %} • Ref: {{ h.mpesa_ref }}{% endif %}</div></div>
{% else %}<p>No archived months yet.</p>{% endfor %}</div>"""

LAND_UI = """<div class="panel" style="text-align:center;padding:24px 16px">
  <span class="unit-tag" style="white-space:nowrap" style="background:#16a34a">FREE 30-DAY TRIAL &middot; NO CARD NEEDED</span>
  <h1 style="margin:12px 0 8px;font-size:24px;line-height:1.25">PayNudge Kenya: Stop Chasing Late Payments Manually</h1>
  <p style="color:#475569;font-size:14px;line-height:1.5">Track unpaid rent, duka credit, and invoices with an automatic <b>3-day grace countdown</b>, smart <b>M-Pesa SMS auto-fill</b>, and 1-tap <b>WhatsApp reminders &amp; PNG receipts</b>.</p>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:16px">
    <a href="/register" class="btn-dark" style="margin:0;text-decoration:none">Start Free (30 Days)</a>
    <a href="/login" class="btn-sm" style="padding:11px;font-size:14px">Sign In</a>
  </div><div style="margin-top:12px;font-size:13px;color:#475569">Need help or a quick demo? <a href="https://wa.me/254733500407?text=Hi%20PayNudge%20Kenya" target="_blank" style="color:#16a34a;font-weight:bold;text-decoration:underline">Chat on WhatsApp (0733 500 407)</a></div>
</div>

<div class="panel" style="background:#f8fafc">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
    <h3 style="margin:0;font-size:15px">Live WhatsApp Reminder Preview</h3>
    <span style="font-size:11px;color:#16a34a;font-weight:700">1-Tap Send</span>
  </div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-bottom:10px">
    <button type="button" id="pv-rent" onclick="showPv('rent')" class="btn-dark" style="margin:0;padding:7px;font-size:12px">🏠 Rentals</button>
    <button type="button" id="pv-shop" onclick="showPv('shop')" class="btn-sm" style="padding:7px;font-size:12px">🛒 Duka/Shop</button>
    <button type="button" id="pv-work" onclick="showPv('work')" class="btn-sm" style="padding:7px;font-size:12px">💼 Services</button>
  </div>
  <div style="background:#dcf8c6;border:1px solid #bbf7d0;border-radius:12px;padding:12px;font-size:12.5px;line-height:1.5;color:#1e293b;white-space:pre-line;font-family:sans-serif" id="pv-box">Hello *Brian Kamau* (Unit B4),
Friendly reminder from *Kilimani Heights Apts*:
&bull; Rent: KES 18,000
&bull; Water / Garbage: KES 1,200
&bull; Paid: KES 10,000
*Balance Due: KES 9,200* (Due: 05 Jan)

Pay via M-Pesa Paybill 247247 Acc 019283. Thank you!</div>
  <script>
  const PVS = {
    rent: "Hello *Brian Kamau* (Unit B4),\nFriendly reminder from *Kilimani Heights Apts*:\n• Rent: KES 18,000\n• Water / Garbage: KES 1,200\n• Paid: KES 10,000\n*Balance Due: KES 9,200* (Due: 05 Jan)\n\nPay via M-Pesa Paybill 247247 Acc 019283. Thank you!",
    shop: "Hello *Grace Wanjiku* (0712***890),\nFriendly reminder from *Umoja Wholesale Store*:\n• Goods / Items: KES 14,500\n• Delivery: KES 500\n• Paid: KES 5,000\n*Balance Due: KES 10,000* (Due: Today)\n\nPay via M-Pesa Till 5489210. Thank you!",
    work: "Hello *David Ochieng* (INV-108),\nFriendly reminder from *Nairobi Creative Studio*:\n• Service Fee: KES 25,000\n• Extra Revisions: KES 3,000\n• Paid: KES 15,000\n*Balance Due: KES 13,000* (Due: 10 Jan)\n\nPay via M-Pesa Till 882190. Thank you!"
  };
  function showPv(k){
    document.getElementById("pv-box").textContent = PVS[k];
    ["rent","shop","work"].forEach(x=>{
      const b = document.getElementById("pv-"+x);
      b.className = (x===k) ? "btn-dark" : "btn-sm";
      b.style.margin = "0"; b.style.padding = "7px"; b.style.fontSize = "12px";
    });
  }
  </script>
</div>

<div class="panel">
  <h3 style="margin-top:0">Built for Every Kenyan Business</h3>
  <p style="font-size:13px;color:#334155;line-height:1.6;margin-bottom:0">
    &#10003; <b>Landlords &amp; Property Managers:</b> Track monthly rent, water bills, and M-Pesa codes.<br>
    &#10003; <b>Shops &amp; Wholesalers:</b> Monitor credit sales with an automatic 3-day grace countdown.<br>
    &#10003; <b>Freelancers, Schools &amp; SACCOs:</b> Paste M-Pesa SMS to auto-fill payments and share PNG receipts.<br>
    &#10003; <b>Simple Pricing:</b> Free up to 8 clients &amp; 30-day full access &mdash; upgrade anytime to unlimited Pro for <b>KES 1,500/mo</b>.
  </p>
</div>"""

REG_UI = """<div class="panel"><h2>Create Business Account</h2><form method="post">
<p><input name="owner_name" placeholder="Your Full Name" required></p><p><input name="biz" placeholder="Business Name (e.g. Emolga)" required></p>
<p><select name="niche" required><option value="" disabled selected>-- Select Business Niche --</option>{opts}</select></p>
<p><input name="pay_info" placeholder="Where Payment Is Made (e.g. Paybill: 60400800)"></p>
<p><input type="email" name="email" placeholder="Email Address" required></p>
<p><div style="position:relative;display:flex;align-items:center"><input type="password" name="pw" minlength="6" placeholder="Password" required><button type="button" onclick="const i=this.previousElementSibling;const show=i.type==='password';i.type=show?'text':'password';this.textContent=show?'🙈':'👁️';" style="position:absolute;right:10px;background:none;border:none;cursor:pointer;font-size:16px;padding:0;line-height:1" title="Show/Hide Password">👁️</button></div></p>
<button class="btn-dark">Create Account</button></form><p><a href="/login">Already have an account? Sign in</a></p></div>"""

LOG_UI = """<div class="panel"><h2>Sign In</h2><form method="post">
<p><input type="text" name="email" placeholder="Username or Email" required></p>
<p><div style="position:relative;display:flex;align-items:center"><input type="password" name="pw" placeholder="Password" required><button type="button" onclick="const i=this.previousElementSibling;const show=i.type==='password';i.type=show?'text':'password';this.textContent=show?'🙈':'👁️';" style="position:absolute;right:10px;background:none;border:none;cursor:pointer;font-size:16px;padding:0;line-height:1" title="Show/Hide Password">👁️</button></div></p>
<button class="btn-dark" style="color:#fff">Log In</button></form><p><a href="/register">Create Business Account</a> · <a href="/reset-pw">Forgot Password?</a></p></div>"""

DASH_UI = """<div class="top" style="align-items:center">
  <div>
    <h2 style="margin:0">{{ u.biz }}</h2>
    <small style="color:#64748b">{{ u.pay_info }} • Overdue after {{ u.grace_days }}d</small>
  </div>
  <div style="display:flex;gap:6px;align-items:center">
    {% if u.id == 1 or 'emolga' in ((u.email or '')|lower) or u.is_admin %}<a class="btn-sm" style="background:#fef3c7;color:#92400e;font-weight:700;padding:8px 10px" href="/admin">Admin</a>{% endif %}
    {% if (u.email or "")|lower == "fnorvine@gmail.com" %}<a class="btn-sm" style="background:#fef3c7;color:#92400e;font-weight:700;padding:8px 10px" href="/admin">Admin</a>{% endif %}<button type="button" onclick="var d=document.getElementById('app-menu-drawer');d.style.display=(d.style.display==='none'?'block':'none');" style="background:#0f172a;color:#fff;border:none;border-radius:8px;padding:8px 12px;font-weight:700;font-size:13px;cursor:pointer">☰ Menu</button>
  </div>
</div>

<div id="app-menu-drawer" style="display:none;background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:12px;margin-bottom:12px">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
    <strong style="font-size:13px;color:#0f172a">Menu, Plans & Property Exports</strong>
    <button type="button" onclick="document.getElementById('app-menu-drawer').style.display='none'" style="background:none;border:none;font-size:16px;font-weight:700;color:#64748b;cursor:pointer">✕</button>
  </div>
  <div id="menu-pro-slot"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin-bottom:10px">
    {% if u.id == 1 or u.is_admin or "emolga" in ((u.email or "")|lower) %}<a class="btn-sm" style="text-align:center;padding:8px;background:#fef3c7;color:#92400e" href="/admin">🛡️ Admin</a>{% endif %}<a class="btn-sm" style="text-align:center;padding:8px" href="/history">📅 Past Months</a>
    <a class="btn-sm btn-blue" style="text-align:center;padding:8px" href="/export/all">📊 All Report</a>
    <a class="btn-sm" style="text-align:center;padding:8px;background:#fee2e2;color:#991b1b" href="/logout">🚪 Logout</a>
  </div>
  <details class="panel"><summary style="font-weight:700;font-size:13px;cursor:pointer">Business Settings, Password & Monthly Reset</summary>
<form method="post" action="/settings" style="margin-top:10px">
<select onchange="if(this.value){var p=this.value.split('|');var f=this.form;f.id_lbl.value=p[0];f.c1_lbl.value=p[1];f.c2_lbl.value=p[2];}" style="width:100%;padding:8px;margin-bottom:8px;border-radius:8px;border:1px solid #cbd5e1;font-size:13px;background:#f8fafc">
  <option value="">⚡ Switch Business Niche Preset...</option>
  <option value="House / Unit No|Rent|Water / Garbage">🏠 Landlord / Rentals (Rent & Water)</option>
  <option value="Phone / Customer|Goods / Items|Delivery / Balance">🛒 Duka / Retail Credit (Goods & Delivery)</option>
  <option value="Invoice / Job No|Service Fee|Materials / Extra">💼 Freelancer / Agency (Service & Materials)</option>
  <option value="Student / Member ID|Tuition / Fee|Books / Uniform">🎓 School / Gym / Chama (Fees & Extras)</option>
</select><div class="grid2">
<input name="biz" value="{{ u.biz }}" placeholder="Business Name"><input name="pay_info" value="{{ u.pay_info }}" placeholder="Where Payment Is Made">
<input name="id_lbl" value="{{ u.id_lbl }}" placeholder="ID Label"><input name="grace_days" type="number" value="{{ u.grace_days }}" placeholder="Grace Days">
<input name="c1_lbl" value="{{ u.c1_lbl }}" placeholder="Charge 1"><input name="c2_lbl" value="{{ u.c2_lbl }}" placeholder="Charge 2"></div>
<div style="position:relative;display:flex;align-items:center"><input name="new_pw" type="password" placeholder="New Password (Leave blank to keep)" style="margin-top:8px"><button type="button" onclick="const i=this.previousElementSibling;const show=i.type==='password';i.type=show?'text':'password';this.textContent=show?'🙈':'👁️';" style="position:absolute;right:10px;background:none;border:none;cursor:pointer;font-size:16px;padding:0;line-height:1" title="Show/Hide Password">👁️</button></div>
<button class="btn-sm" style="width:100%;margin-top:8px;padding:9px">Save Changes</button></form>
<form method="post" action="/reset-month"><button class="btn-sm" style="width:100%;margin-top:6px;padding:9px;background:#fef3c7;color:#92400e">Archive & Roll Over to Next Month</button></form>
<form method="post" action="/delete-account" onsubmit="return confirm('Permanently delete your account and ALL tenant/meter records? This cannot be undone.')" style="margin-top:14px;padding-top:12px;border-top:1px solid #fecaca">
  <div style="font-size:12px;font-weight:700;color:#b91c1c;margin-bottom:6px">Danger Zone: Permanent Account Deletion</div>
  <input type="password" name="confirm_pw" placeholder="Enter password to permanently delete account" required style="width:100%;padding:8px;margin-bottom:8px;border-radius:8px;border:1px solid #fca5a5;font-size:13px">
  <button type="submit" style="width:100%;padding:9px;background:#dc2626;color:#fff;border:none;border-radius:8px;font-weight:700;font-size:13px;cursor:pointer">Permanently Delete My Account</button>
</form></details>
</div>
<script>
(function(){
  var pb = document.getElementById('pro-box-wrap');
  var slot = document.getElementById('menu-pro-slot');
  if (pb && slot) { slot.appendChild(pb); }
})();
</script>
{% if next_over %}<div class="panel" style="background:#fef2f2;border:1px solid #fecaca;padding:10px 12px"><div style="display:flex;justify-content:space-between;align-items:center"><b style="color:#b91c1c">Action Needed: {{ over_cnt }} Overdue</b><span id="q-stat" style="font-size:11px;font-weight:700;color:#991b1b"></span></div><small id="q-info">{{ next_over.name }} (KES {{ "{:,.0f}".format(next_over.bal) }})</small><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px"><a id="q-btn" class="wa-btn" style="background:#dc2626;margin:0" href="/wa/{{ next_over.id }}">Send WhatsApp (1/{{ over_cnt }})</a><button type="button" onclick="nextQueue()" class="btn-sm" style="background:#fff;border:1px solid #fca5a5;color:#b91c1c;padding:8px">Skip to Next &rarr;</button></div></div>
<script>
const OVER_Q = [{% for r in recs if r.is_over %}{id:{{ r.id }},name:{{ r.name|tojson }},bal:{{ r.bal }}},{% endfor %}];
let qIdx = 0;
function renderQ(){
  if(!OVER_Q.length) return;
  const item = OVER_Q[qIdx % OVER_Q.length];
  document.getElementById("q-stat").textContent = "Queue: " + ((qIdx % OVER_Q.length)+1) + " of " + OVER_Q.length;
  document.getElementById("q-info").textContent = item.name + " (KES " + Number(item.bal).toLocaleString() + ")";
  const btn = document.getElementById("q-btn");
  btn.href = "/wa/" + item.id;
  btn.textContent = "Send WhatsApp (" + ((qIdx % OVER_Q.length)+1) + "/" + OVER_Q.length + ")";
}
function nextQueue(){ qIdx++; renderQ(); }
document.getElementById("q-btn")?.addEventListener("click", ()=>{ setTimeout(nextQueue, 600); });
</script>{% endif %}
<div class="kpis"><div class="kpi"><small>Unpaid Bal</small><b style="color:#dc2626">KES {{ "{:,.0f}".format(unpaid_tot) }}</b></div>
<div class="kpi"><small>Overdue</small><b style="color:#d97706">{{ over_cnt }} Clients</b></div>
<div class="kpi"><small>Collected</small><b style="color:#16a34a">KES {{ "{:,.0f}".format(coll_tot) }}</b></div></div>
<div class="panel"><form method="post"><div class="grid2">
<input name="unit_id" placeholder="{{ u.id_lbl }}"><input name="name" placeholder="Client / Tenant Name" required>
<input name="phone" placeholder="WhatsApp (07... or 254)" required><input name="due" type="date" required>
<input name="c1" type="number" step="1" placeholder="{{ u.c1_lbl }} (KES)" required><input name="c2" type="number" step="1" placeholder="{{ u.c2_lbl }} (KES)"></div><select name="freq" style="margin-top:8px"><option value="monthly">Billing Cycle: Monthly (Auto-accumulates)</option><option value="weekly">Billing Cycle: Weekly (Auto-accumulates)</option><option value="once">Billing Cycle: One-Time Invoice / Credit</option></select>
<button class="btn-dark">+ Add Record</button></form></div>
<div class="panel"><form method="POST"><input type="hidden" name="action" value="bulk_meters"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;flex-wrap:wrap;gap:6px"><strong style="font-size:14px">💧 12-Month Water & Rent Sheet</strong><div style="display:flex;align-items:center;gap:6px"><a href="/meters-csv" class="btn-sm" style="background:#dcfce7;color:#166534;font-weight:700;text-decoration:none">📥 Export Excel</a><span style="font-size:12px;color:#64748b">KES/Unit:</span><input type="number" name="water_rate" value="{{ m_rate|int }}" style="width:68px;padding:4px 6px;margin:0;font-size:12px"></div></div><div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:11px;text-align:center"><thead><tr style="background:#0f172a;color:#fff"><th style="text-align:left;padding:6px;position:sticky;left:0;background:#0f172a">House / Name</th><th style="padding:6px">Rent</th><th style="padding:6px;background:#1e293b">Prev</th>{% for mo in mos %}<th style="padding:6px">{{ mo }}</th>{% endfor %}</tr></thead><tbody>{% if not m_recs %}<tr><td colspan="15" style="padding:14px;color:#64748b">Add your houses/tenants above first, then enter meter readings across Jan–Dec here.</td></tr>{% endif %}{% for r in m_recs %}<tr class="xl-row" data-rent="{{ r['c1'] }}" data-rate="{{ m_rate }}" style="border-bottom:1px solid #e2e8f0"><td style="text-align:left;padding:6px;font-weight:700;white-space:nowrap;position:sticky;left:0;background:#fff">{{ r['unit_id'] }} {{ r['name'] }}</td><td style="padding:6px">{{ "{:,.0f}".format(r['c1']) }}</td><td style="padding:4px;background:#f8fafc"><input type="number" step="0.1" name="st_{{ r['id'] }}" value="{{ m_starts.get(r['id'], 0) }}" class="xl-st" style="width:54px;padding:4px;text-align:center;font-size:11px;margin:0"></td>{% for mo in mos %}{% set cell = m_matrix.get(r['id'], {}).get(mo) %}<td style="padding:4px"><input type="number" step="0.1" name="m_{{ r['id'] }}_{{ mo }}" value="{{ cell['r']|int if cell else '' }}" placeholder="-" class="xl-mo" style="width:54px;padding:4px;text-align:center;font-size:11px;margin:0"><div class="xl-tot" style="font-size:10px;font-weight:700;color:#0369a1;margin-top:2px;white-space:nowrap">{{ "{:,.0f}".format(cell['t']) if cell else '' }}</div></td>{% endfor %}</tr>{% endfor %}</tbody></table></div><button type="submit" class="btn-dark" style="margin-top:10px;padding:10px">✅ Calculate & Save All 12 Months</button></form></div><script>document.querySelectorAll(".xl-row").forEach(row=>{const rent=parseFloat(row.dataset.rent)||0,rate=parseFloat(row.dataset.rate)||200,st=row.querySelector(".xl-st"),ins=row.querySelectorAll(".xl-mo"),tots=row.querySelectorAll(".xl-tot");function calc(){let p=parseFloat(st.value);ins.forEach((inp,i)=>{const v=parseFloat(inp.value);if(!isNaN(v)&&!isNaN(p)){const u=Math.max(0,v-p);tots[i].textContent=u+"u | "+(rent+u*rate).toLocaleString();p=v}else{tots[i].textContent=""}})}st.addEventListener("input",calc);ins.forEach(i=>i.addEventListener("input",calc));calc()});</script><form method="get"><input name="tab" type="hidden" value="{{ tab }}"><input name="q" value="{{ q }}" placeholder="Search by name, {{ u.id_lbl }} or M-Pesa code..."></form>
<div class="tabs">{% for k, lbl in [('all','All'),('overdue','Overdue'),('unpaid','Unpaid'),('paid','Paid')] %}
<a class="tab {{ 'on' if tab==k else '' }}" href="/?tab={{ k }}&q={{ q }}">{{ lbl }}</a>{% endfor %}</div>
<div class="cards-grid">{% for r in recs %}<div class="rec"><div><div><span class="unit-tag" style="white-space:nowrap">{{ r.unit_id or '-' }}</span> <b>{{ r.name }}</b></div>
<div style="font-size:12px;color:#475569;margin:4px 0">{{ u.c1_lbl }}: <b>{{ "{:,.0f}".format(r.c1) }}</b> + {{ u.c2_lbl }}: <b>{{ "{:,.0f}".format(r.c2) }}</b> • Paid: <span style="color:#16a34a">{{ "{:,.0f}".format(r.paid) }}</span></div>
<div style="font-size:13px">{% if r.overpaid > 0 %}<span style="color:#15803d">Overpaid by: <b>KES {{ "{:,.0f}".format(r.overpaid) }}</b></span>{% else %}Balance: <b>KES {{ "{:,.0f}".format(r.bal) }}</b>{% endif %} <small>({{ r.freq|upper }} • Next Due: {{ r.next_due }})</small></div>
{% if r.mtr %}<div style="font-size:12px;color:#0f766e;margin-top:4px">Water Meter ({{ r.mtr }})</div>{% endif %}{% if r.mpesa_ref %}<div style="font-size:11px;color:#0284c7">Ref: {{ r.mpesa_ref }} ({{ r.paid_date }})</div>{% endif %}
{% if r.months %}<div style="display:flex;flex-wrap:wrap;gap:4px;margin-top:6px">{% for m in r.months %}<span style="background:{{ m.bg }};color:{{ m.fg }};padding:2px 6px;border-radius:5px;font-size:10px;font-weight:800">{{ m.lbl }}: {{ m.st }}</span>{% endfor %}</div>{% endif %}
<span class="pill" style="background:{{ r.pill_bg }};color:{{ r.pill_fg }}">{{ r.badge }}</span>
{% if r.reminded_at %}<div style="font-size:10px;color:#16a34a;margin-top:3px">✓ Reminded {{ r.reminded_at }}</div>{% endif %}</div>
<div><a class="wa-btn" href="/wa/{{ r.id }}">WhatsApp</a>
<form method="post" action="/pay/{{ r.id }}"><input class="mini-in" name="amt" type="number" step="1" placeholder="Amt (blank=full)">
<input class="mini-in" name="ref" placeholder="M-Pesa Code or Paste SMS" oninput="parseMpesa(this)"><button class="btn-dark" style="margin:0;padding:7px;font-size:12px">Record Pay</button></form>
<div class="links">{% if r.paid > 0 %}<a href="/rcpt/{{ r.id }}" style="color:#16a34a">Receipt</a>{% endif %}<a href="/edit/{{ r.id }}" style="color:#4f46e5">Edit</a><a href="/export/{{ r.id }}" style="color:#0284c7">Statement</a><a href="/del/{{ r.id }}" style="color:#dc2626">Delete</a></div></div></div>
{% else %}<div class="panel" style="grid-column:1/-1">No records found.</div>{% endfor %}</div>"""

EXP_UI = """<div class="top no-print" style="gap:6px">
  <button id="img-btn" onclick="saveImg()" class="btn-dark" style="margin:0;padding:8px;background:#16a34a">Save Receipt Image</button>
  <button onclick="window.print()" class="btn-dark" style="margin:0;padding:8px">Print / PDF</button>
  {% if recs|length == 1 and target not in ["all", "group"] %}<a href="/rcpt/{{ recs[0].id }}" class="btn-sm" style="background:#16a34a;color:#fff;padding:9px 12px">WhatsApp Receipt</a>{% endif %}<a href="/export/{{ target }}?fmt=csv{% if grp_name %}&grp={{ grp_name|urlencode }}{% endif %}" class="btn-sm" style="padding:9px 12px">Excel / CSV</a>
  <a href="/" class="btn-sm" style="padding:9px 12px">Back</a>
</div>
<div class="panel" style="background:#fff">
  <div class="top"><div><h2 style="margin:0">{{ u.biz }}</h2><small>{{ u.pay_info }}</small></div>
  <div style="text-align:right"><b>Statement: {{ title }}</b><br><small>{{ today }}</small></div></div><hr>
  {% for r in recs %}<div class="panel" style="border:1px solid #e2e8f0;box-shadow:none">
    <div class="top"><div><span class="unit-tag" style="white-space:nowrap">{{ r.unit_id or '-' }}</span> <b>{{ r.name }}</b><br><small>Phone: {{ r.phone }} • Due: {{ r.due }}</small></div><b style="color:{{ r.pill_fg }}">{{ r.st }}</b></div>
    <div class="grid2" style="font-size:13px;margin-top:6px"><div>{{ u.c1_lbl }}: KES {{ "{:,.0f}".format(r.c1) }}</div><div>{{ u.c2_lbl }}: KES {{ "{:,.0f}".format(r.c2) }}</div>
    <div>Paid: <span style="color:#16a34a">KES {{ "{:,.0f}".format(r.paid) }}</span></div><div>Balance: <b style="color:#dc2626">KES {{ "{:,.0f}".format(r.bal) }}</b></div></div>
    {% if r.mtr %}<div style="font-size:12px;color:#0f766e;margin-top:4px">Water Meter ({{ r.mtr }})</div>{% endif %}{% if r.mpesa_ref %}<div style="font-size:12px;color:#0284c7;margin-top:4px">Payment Ref: {{ r.mpesa_ref }} ({{ r.paid_date }})</div>{% endif %}
  </div>{% endfor %}
  <div class="top" style="margin-top:8px"><span>Collected: <b style="color:#16a34a">KES {{ "{:,.0f}".format(coll) }}</b></span><span>Balance Due: <b style="color:#dc2626">KES {{ "{:,.0f}".format(due_tot) }}</b></span></div>
</div>
<script>
const DATA = {biz:{{ u.biz|tojson }},pay:{{ u.pay_info|tojson }},title:{{ title|tojson }},today:{{ today|tojson }},c1:{{ u.c1_lbl|tojson }},c2:{{ u.c2_lbl|tojson }},coll:"{{ "{:,.0f}".format(coll) }}",due:"{{ "{:,.0f}".format(due_tot) }}",rows:[{% for r in recs %}{u:{{ (r.unit_id or "-")|tojson }},n:{{ r.name|tojson }},d:{{ r.due|tojson }},c1:"{{ "{:,.0f}".format(r.c1) }}",c2:"{{ "{:,.0f}".format(r.c2) }}",p:"{{ "{:,.0f}".format(r.paid) }}",b:"{{ "{:,.0f}".format(r.bal) }}",ref:{{ r.mpesa_ref|tojson }},st:{{ r.st|tojson }}},{% endfor %}]};
function saveImg(){const cv=document.createElement("canvas"),ctx=cv.getContext("2d");cv.width=720;cv.height=240+DATA.rows.length*155;ctx.fillStyle="#fff";ctx.fillRect(0,0,cv.width,cv.height);ctx.fillStyle="#0f172a";ctx.font="bold 28px sans-serif";ctx.fillText(DATA.biz,32,52);ctx.fillStyle="#64748b";ctx.font="18px sans-serif";ctx.fillText(DATA.pay||"Official Statement",32,80);ctx.textAlign="right";ctx.fillStyle="#0f172a";ctx.font="bold 20px sans-serif";ctx.fillText("Statement: "+DATA.title,688,52);ctx.fillStyle="#64748b";ctx.font="17px sans-serif";ctx.fillText(DATA.today,688,80);ctx.textAlign="left";ctx.strokeStyle="#e2e8f0";ctx.beginPath();ctx.moveTo(32,102);ctx.lineTo(688,102);ctx.stroke();let y=125;DATA.rows.forEach(r=>{ctx.strokeStyle="#cbd5e1";ctx.strokeRect(32,y,656,135);ctx.fillStyle="#0f172a";ctx.font="bold 21px sans-serif";ctx.fillText("["+r.u+"] "+r.n,48,y+34);ctx.textAlign="right";ctx.fillStyle=r.st==="PAID"?"#16a34a":"#dc2626";ctx.fillText(r.st,670,y+34);ctx.textAlign="left";ctx.fillStyle="#334155";ctx.font="18px sans-serif";ctx.fillText(DATA.c1+": KES "+r.c1+"   |   "+DATA.c2+": KES "+r.c2,48,y+68);ctx.fillText("Paid: KES "+r.p+"   |   Balance: KES "+r.b+" (Due "+r.d+")",48,y+98);if(r.ref){ctx.fillStyle="#0284c7";ctx.font="16px sans-serif";ctx.fillText("Payment Ref: "+r.ref,48,y+122);}y+=155;});ctx.fillStyle="#16a34a";ctx.font="bold 22px sans-serif";ctx.fillText("Collected: KES "+DATA.coll,32,y+35);ctx.textAlign="right";ctx.fillStyle="#dc2626";ctx.fillText("Balance Due: KES "+DATA.due,688,y+35);const a=document.createElement("a");a.download=DATA.title.replace(/\s+/g,"_")+"_receipt.png";a.href=cv.toDataURL("image/png");a.click();}
</script>"""

EDIT_UI = """<div class="panel"><div class="top"><h3 style="margin:0">Edit Record</h3><a href="/" class="btn-sm">Cancel</a></div>
<form method="post" style="margin-top:10px"><div class="grid2">
<div><small>{{ u.id_lbl }}</small><input name="unit_id" value="{{ r.unit_id or '' }}"></div>
<div><small>Client / Tenant Name</small><input name="name" value="{{ r.name }}" required></div>
<div><small>WhatsApp Phone</small><input name="phone" value="{{ r.phone }}" required></div>
<div><small>Due Date</small><input name="due" type="date" value="{{ r.due }}" required></div>
<div><small>{{ u.c1_lbl }}</small><input name="c1" type="number" step="1" value="{{ r.c1|int }}" required></div>
<div><small>{{ u.c2_lbl }}</small><input name="c2" type="number" step="1" value="{{ r.c2|int }}"></div>
<div><small>Total Paid</small><input name="paid" type="number" step="1" value="{{ r.paid|int }}"></div>
<div><small>M-Pesa Code</small><input name="mpesa_ref" value="{{ r.mpesa_ref or '' }}"></div>
</div><button class="btn-dark">Save Updates</button></form></div>"""


PRO_BOX = """<div id="pro-box-wrap" id="pro-box-wrap" class="panel" style="background:{{ '#fef2f2' if expired else ('#fffbeb' if days_left <= 3 else '#f8fafc') }};border:1px solid {{ '#fecaca' if expired else ('#fde68a' if days_left <= 3 else '#cbd5e1') }};margin-bottom:12px">
<div class="top"><b>{{ p_info['name'] }}</b><span class="unit-tag" style="white-space:nowrap" style="background:{{ '#dc2626' if expired else '#0f172a' }}">{{ cur_cnt }} / {{ 'Unlimited' if p_info['max_units'] > 9000 else p_info['max_units'] }} Units</span></div>
<div style="font-size:12px;margin:4px 0 8px;color:{{ '#dc2626' if expired else '#475569' }}">{% if expired %}<b>EXPIRED — Pick a plan below to unlock</b>{% else %}{% if days_left <= 3 %}<b style="color:#d97706">⚠️ Renew soon: {{ days_left }} day(s) left</b>{% else %}<b>{{ days_left }} days left</b>{% endif %} (Exp: {{ u['expires_at'] }}){% endif %}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;text-align:center">
<a href="/subscribe?plan=lite" class="btn-sm" style="background:#dcfce7;color:#15803d;padding:8px 4px;border-radius:8px;text-decoration:none"><small style="font-weight:700;text-transform:uppercase;letter-spacing:.4px">Starter</small><br><b style="font-size:14px">KES 400</b><br><small>1–6 units</small></a>
<a href="/subscribe?plan=standard" class="btn-sm" style="background:#dbeafe;color:#1d4ed8;padding:8px 4px;border-radius:8px;text-decoration:none"><small style="font-weight:700;text-transform:uppercase;letter-spacing:.4px">Growth</small><br><b style="font-size:14px">KES 900</b><br><small>7–20 units</small></a>
<a href="/subscribe?plan=pro" class="btn-sm" style="background:#fef3c7;color:#b45309;padding:8px 4px;border-radius:8px;text-decoration:none"><small style="font-weight:700;text-transform:uppercase;letter-spacing:.4px">Business Pro</small><br><b style="font-size:14px">KES 1,500</b><br><small>21–50 units</small></a>
<a href="/subscribe?plan=agency" class="btn-sm" style="background:#f3e8ff;color:#6b21a8;padding:8px 4px;border-radius:8px;text-decoration:none"><small style="font-weight:700;text-transform:uppercase;letter-spacing:.4px">Agency</small><br><b style="font-size:14px">KES 2,000</b><br><small>Unlimited + Folders</small></a>
</div>{% if plan_key == 'agency' %}<div style="margin-top:8px;padding-top:8px;border-top:1px dashed #cbd5e1;display:flex;gap:5px;flex-wrap:wrap;align-items:center"><span style="font-size:11px;font-weight:700;color:#6b21a8">Properties:</span><a href="/" class="btn-sm" style="font-size:11px;padding:3px 8px;background:{{ '#6b21a8' if not grp else '#f3e8ff' }};color:{{ '#fff' if not grp else '#6b21a8' }}">All</a>{% for g in groups %}<a href="/?grp={{ g }}" class="btn-sm" style="font-size:11px;padding:3px 8px;background:{{ '#6b21a8' if grp==g else '#f3e8ff' }};color:{{ '#fff' if grp==g else '#6b21a8' }}">{{ g }}</a>{% endfor %}{% if not groups %}<span style="font-size:11px;color:#64748b">Tip: Name units like "Block A - 101" to auto-group</span>{% endif %}</div>
{% if grp_stats %}
<div style="margin-top:8px;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:6px">
  {% for gs in grp_stats %}
  <div style="background:#fff;border:1px solid {{ '#6b21a8' if grp==gs.name else '#e9d5ff' }};border-radius:8px;padding:8px;font-size:11px">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px">
      <strong style="color:#4c1d95;font-size:12px">{{ gs.name }}</strong>
      <span style="background:#f3e8ff;color:#6b21a8;padding:1px 6px;border-radius:10px;font-weight:700">{{ gs.units }} units</span>
    </div>
    <div style="color:#16a34a">Collected: <b>KES {{ "{:,.0f}".format(gs.collected) }}</b></div>
    <div style="color:#dc2626">Pending: <b>KES {{ "{:,.0f}".format(gs.pending) }}</b></div>
    <div style="color:#64748b;margin-bottom:6px">Expected: KES {{ "{:,.0f}".format(gs.expected) }}</div>
    <div style="display:flex;gap:4px">
      <a href="/export/group?grp={{ gs.name|urlencode }}&fmt=csv" class="btn-sm" style="flex:1;text-align:center;padding:5px;background:#1e293b;color:#fff;font-size:10px">⬇ CSV</a>
      <a href="/export/group?grp={{ gs.name|urlencode }}" class="btn-sm" style="flex:1;text-align:center;padding:5px;background:#6b21a8;color:#fff;font-size:10px">📄 PDF / Statement</a>
    </div>
  </div>
  {% endfor %}
</div>
{% endif %}
{% else %}<div style="margin-top:8px;padding-top:6px;border-top:1px dashed #cbd5e1;font-size:11px;color:#6b21a8;text-align:center"><b>Agency Exclusive (KES 2,000):</b> Auto-group &amp; filter units by Building / Plot</div>{% endif %}<div style="font-size:11px;color:#64748b;margin-top:6px;text-align:center">Send M-Pesa to <b>0733500407</b> <button type="button" onclick="navigator.clipboard.writeText('0733500407');this.innerText='Copied!';setTimeout(()=>this.innerText='Copy',1500)" style="padding:2px 7px;font-size:10px;border:1px solid #94a3b8;border-radius:6px;background:#fff;cursor:pointer;margin-left:3px">Copy</button>, then tap a plan above to confirm on WhatsApp</div></div>"""
