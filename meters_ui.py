METERS_HTML = """
<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
  <div><div style="font-size:17px;font-weight:800">💧 Multi-Month Water Sheet</div>
  <div style="font-size:11px;color:#64748b">Rent + ((Month Read - Prev Read) × Rate)</div></div>
  <a href="/" class="btn-sm">← Back</a>
</div>

<div class="panel">
  <form method="POST" style="display:flex;gap:8px;align-items:center;justify-content:space-between">
    <input type="hidden" name="action" value="rate">
    <span style="font-size:13px;font-weight:700">KES per Unit:</span>
    <div style="display:flex;gap:6px">
      <input type="number" name="water_rate" value="{{ rate|int }}" style="width:80px;padding:6px">
      <button class="btn-sm" style="background:#0f172a;color:#fff;padding:6px 12px">Save</button>
    </div>
  </form>
</div>

<div class="panel">
  <div style="font-size:12px;color:#475569;margin-bottom:8px">
    Enter <b>Start/Dec</b> reading, then fill <b>1 month or all 5+ months at once</b>. Leave future months blank.
  </div>
  <form method="POST">
    <div style="overflow-x:auto">
      <table style="width:100%;border-collapse:collapse;font-size:12px;text-align:center">
        <thead>
          <tr style="background:#0f172a;color:#fff">
            <th style="text-align:left;padding:6px">House / Name</th>
            <th style="padding:6px">Rent</th>
            <th style="padding:6px;background:#1e293b">Start</th>
            {% for mo in months %}
              <th style="padding:6px">{{ mo }}</th>
            {% endfor %}
          </tr>
        </thead>
        <tbody>
          {% for r in recs %}
          <tr class="m-row" data-rent="{{ r['c1_real'] }}" data-rate="{{ rate }}" style="border-bottom:1px solid #e2e8f0">
            <td style="text-align:left;padding:6px;font-weight:700;white-space:nowrap">{{ r['unit_id'] }} {{ r['name'] }}</td>
            <td style="padding:6px">{{ "{:,.0f}".format(r['c1_real']) }}</td>
            <td style="padding:4px;background:#f8fafc">
              <input type="number" step="0.1" name="start_{{ r['id'] }}" value="{{ starts[r['id']] }}" class="st-in" style="width:58px;padding:4px;text-align:center;font-size:12px">
            </td>
            {% for mo in months %}
              {% set cell = matrix.get(r['id'], {}).get(mo) %}
              <td style="padding:4px">
                <input type="number" step="0.1" name="m_{{ r['id'] }}_{{ mo }}" value="{{ cell['reading']|int if cell else '' }}" placeholder="-" class="mo-in" style="width:58px;padding:4px;text-align:center;font-size:12px">
                <div class="mo-tot" style="font-size:10px;font-weight:700;color:#0369a1;margin-top:2px">
                  {{ "{:,.0f}".format(cell['total']) if cell else '' }}
                </div>
              </td>
            {% endfor %}
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
    <button type="submit" class="btn-dark" style="margin-top:12px">✅ Calculate & Save All Months</button>
  </form>
</div>

<script>
document.querySelectorAll(".m-row").forEach(row => {
  const rent = parseFloat(row.dataset.rent) || 0;
  const rate = parseFloat(row.dataset.rate) || 200;
  const stIn = row.querySelector(".st-in");
  const moIns = row.querySelectorAll(".mo-in");
  const moTots = row.querySelectorAll(".mo-tot");
  function recalc() {
    let prev = parseFloat(stIn.value);
    moIns.forEach((inp, i) => {
      const val = parseFloat(inp.value);
      if (!isNaN(val) && !isNaN(prev)) {
        const units = Math.max(0, val - prev);
        const tot = rent + (units * rate);
        moTots[i].textContent = units + "u | " + tot.toLocaleString();
        prev = val;
      } else {
        moTots[i].textContent = "";
      }
    });
  }
  stIn.addEventListener("input", recalc);
  moIns.forEach(inp => inp.addEventListener("input", recalc));
  recalc();
});
</script>
"""
