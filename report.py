"""Raport HTML dla obserwatora — generowany po każdym kroku agenta."""
import datetime as dt
import html
import json
import os
import re


def _load(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


def _md(text):
    out, in_list = [], False
    for line in text.splitlines():
        esc = html.escape(line)
        esc = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc)
        esc = re.sub(r"`(.+?)`", r"<code>\1</code>", esc)
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{esc[2:]}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line.startswith("### "):
            out.append(f"<h4>{esc[4:]}</h4>")
        elif line.startswith("## "):
            out.append(f"<h3>{esc[3:]}</h3>")
        elif line.strip():
            out.append(f"<p>{esc}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def _equity_series(led):
    pts = []
    for h in led["history"]:
        ts = h["ts"]
        open_stake = sum(b["stake"] for b in led["bets"]
                         if b["created"] <= ts and (b["status"] == "open" or b.get("settled_at", "9") > ts))
        pts.append((ts, round(h["bankroll"] + open_stake, 2), h.get("event", "")))
    return pts


def _chart(pts, start):
    if not pts:
        return "<p class='muted'>Brak danych.</p>"
    W, H, P = 760, 240, 44
    vals = [v for _, v, _ in pts] + [start]
    lo, hi = min(vals), max(vals)
    pad = max(2.0, (hi - lo) * 0.15)
    lo, hi = lo - pad, hi + pad
    n = len(pts)
    xs = [P + (W - P - 12) * (i / max(1, n - 1)) for i in range(n)]
    ys = [12 + (H - 12 - 28) * (1 - (v - lo) / (hi - lo)) for _, v, _ in pts]
    by = 12 + (H - 40) * (1 - (start - lo) / (hi - lo))
    path = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(zip(xs, ys)))
    ticks = ""
    for k in range(5):
        v = lo + (hi - lo) * k / 4
        y = 12 + (H - 40) * (1 - k / 4)
        ticks += (f"<line x1='{P}' x2='{W - 12}' y1='{y:.1f}' y2='{y:.1f}' class='grid'/>"
                  f"<text x='{P - 6}' y='{y + 4:.1f}' class='tick' text-anchor='end'>{v:.0f}</text>")
    data = json.dumps([{"x": x, "y": y, "t": t[:16].replace("T", " "), "v": v, "e": e}
                       for x, y, (t, v, e) in zip(xs, ys, pts)])
    return f"""
<div class="chartwrap">
<svg id="eq" viewBox="0 0 {W} {H}" role="img" aria-label="Kapitał agenta w czasie">
{ticks}
<line x1="{P}" x2="{W - 12}" y1="{by:.1f}" y2="{by:.1f}" class="base"/>
<text x="{W - 14}" y="{by - 6:.1f}" class="tick" text-anchor="end">start {start:.0f}</text>
<path d="{path}" class="line"/>
<line id="cross" y1="12" y2="{H - 28}" class="cross" style="display:none"/>
<circle id="dot" r="5" class="dot" style="display:none"/>
<rect x="{P}" y="0" width="{W - P - 12}" height="{H}" fill="transparent" id="hit"/>
</svg>
<div id="tip" class="tip" style="display:none"></div>
</div>
<script>
(function(){{
 const d={data}; const svg=document.getElementById('eq'), tip=document.getElementById('tip'),
 cr=document.getElementById('cross'), dot=document.getElementById('dot');
 svg.addEventListener('mousemove',ev=>{{
   const r=svg.getBoundingClientRect(); const x=(ev.clientX-r.left)*{W}/r.width;
   let b=d[0]; for(const p of d) if(Math.abs(p.x-x)<Math.abs(b.x-x)) b=p;
   cr.setAttribute('x1',b.x); cr.setAttribute('x2',b.x); cr.style.display='';
   dot.setAttribute('cx',b.x); dot.setAttribute('cy',b.y); dot.style.display='';
   tip.innerHTML='<b>'+b.v.toFixed(2)+' SZ</b><br>'+b.t+'<br><span class="muted">'+b.e+'</span>';
   tip.style.display=''; tip.style.left=(b.x*r.width/{W}+12)+'px'; tip.style.top=(b.y*r.height/{H}-10)+'px';
 }});
 svg.addEventListener('mouseleave',()=>{{tip.style.display='none';cr.style.display='none';dot.style.display='none';}});
}})();
</script>"""


def _bet_rows(bets):
    rows = []
    for b in bets:
        legs = "<br>".join(
            f"{html.escape(l['home'])} – {html.escape(l['away'])} <span class='muted'>{l['kickoff'][:16].replace('T', ' ')} UTC</span>"
            f"<br><b>{html.escape(l['label'])}</b> @{l['odds']}"
            + (f" · wynik {l.get('score')}" if l.get("score") else "")
            + (f" · CLV {l['clv']:+.1%}" if l.get("clv") is not None else "")
            for l in b["legs"])
        st = {"open": "⏳ otwarty", "won": "✅ wygrany", "lost": "❌ przegrany", "void": "↩️ zwrot"}[b["status"]]
        typ = {"single": "pojedynczy", "acca": "AKO", "explore": "eksploracyjny"}.get(b["type"], b["type"])
        prof = "" if b["status"] == "open" else f"{(b['payout'] or 0) - b['stake']:+.2f}"
        rows.append(f"<tr><td>{b['id']}<br><span class='muted'>v{b['algo_version']}</span></td><td>{typ}</td><td>{legs}</td>"
                    f"<td class='num'>{b['odds']}</td><td class='num'>{b['p']:.2f}</td><td class='num'>{b['ev']:+.1%}</td>"
                    f"<td class='num'>{b['stake']:.2f}</td><td class='num'>{b['tax_paid']:.2f}</td>"
                    f"<td class='num'>{b['potential_payout']:.2f}</td><td>{st}</td><td class='num'>{prof}</td></tr>")
    head = ("<tr><th>ID</th><th>Typ</th><th>Zdarzenie</th><th>Kurs</th><th>p</th><th>EV po opł.</th>"
            "<th>Stawka</th><th>Podatek</th><th>Możl. wypłata</th><th>Status</th><th>Wynik SZ</th></tr>")
    return f"<table>{head}{''.join(rows)}</table>" if rows else "<p class='muted'>Brak.</p>"


def build(root):
    led = _load(os.path.join(root, "state", "ledger.json"), None)
    cfg = _load(os.path.join(root, "config.json"), {})
    if led is None:
        return
    import agent  # noqa
    st = agent.stats(led)
    cand = _load(os.path.join(root, "state", "candidates.json"), {})
    learn = _load(os.path.join(root, "state", "learn_report.json"), {})
    retro = open(os.path.join(root, "journal", "retrospektywa.md"), encoding="utf-8").read() \
        if os.path.exists(os.path.join(root, "journal", "retrospektywa.md")) else ""
    changelog = open(os.path.join(root, "journal", "changelog.md"), encoding="utf-8").read() \
        if os.path.exists(os.path.join(root, "journal", "changelog.md")) else ""
    # ostatnie wpisy u góry
    retro_parts = re.split(r"(?=^## )", retro, flags=re.M)
    retro = "".join(reversed([p for p in retro_parts if p.strip()][-15:]))
    ch_parts = re.split(r"(?=^## )", changelog, flags=re.M)
    changelog = "".join(reversed([p for p in ch_parts if p.strip()][-20:]))

    fees = cfg.get("fees", {})
    be = learn.get("breakeven_factor")
    kpi = [
        ("Kapitał", f"{st['equity']:.2f} SZ", f"start {st['start']:.0f} · gotówka {st['bankroll']:.2f}"),
        ("Zysk", f"{st['profit']:+.2f} SZ", f"ROI {st['roi']:+.1%} · oczek. {st['exp_profit']:+.2f}"),
        ("Bilans", f"{st['won']}W / {st['lost']}L", f"zwroty {st['void']} · otwarte {len(st['open'])}"),
        ("Podatek zapłacony", f"{st['tax_paid']:.2f} SZ", f"{fees.get('tax_on_stake', 0):.0%} stawki + prowizja {fees.get('commission_on_net_win', 0):.0%}"),
        ("CLV (średnie)", "—" if st["clv"] is None else f"{st['clv']:+.1%}", "kurs wzięty vs zamknięcie"),
        ("Algorytm", f"v{cfg.get('version', 1)}", f"{len(led.get('algo_history', []))} korekt"),
    ]
    kpi_html = "".join(f"<div class='kpi'><div class='kl'>{a}</div><div class='kv'>{b}</div><div class='ks'>{c}</div></div>"
                       for a, b, c in kpi)
    settled = sorted([b for b in led["bets"] if b["status"] != "open"], key=lambda b: b.get("settled_at", ""), reverse=True)

    near = "".join(
        f"<tr><td>{html.escape(c['home'])} – {html.escape(c['away'])}</td><td>{html.escape(c['label'])}</td>"
        f"<td class='num'>{c['odds']}</td><td class='num'>{c['p_model']:.2f}</td><td class='num'>{c['p_market']:.2f}</td>"
        f"<td class='num'>{c['p_final']:.2f}</td><td class='num'>{c['ev']:+.1%}</td><td>{html.escape('; '.join(c['reject']))}</td></tr>"
        for c in cand.get("near_misses", []))
    near_html = ("<table><tr><th>Mecz</th><th>Typ</th><th>Kurs</th><th>p model</th><th>p rynek</th><th>p końcowe</th>"
                 f"<th>EV po opł.</th><th>Powód odrzucenia</th></tr>{near}</table>") if near else "<p class='muted'>Brak.</p>"

    roi = learn.get("roi_by_threshold", {})
    def _pct(x):
        return "—" if x is None else f"{x:+.1%}"
    roi_rows = "".join(f"<tr><td>{float(k):.0%}</td><td class='num'>{v['n']}</td><td class='num'>{_pct(v['roi'])}</td></tr>"
                       for k, v in roi.items())
    lg = learn.get("league", {})
    lg_rows = "".join(f"<tr><td>{k} · {agent.LEAGUES[k][1]}</td><td class='num'>{v['n']}</td><td class='num'>{v.get('w_opt', '—')}</td>"
                      f"<td class='num'>{cfg.get('league_weight', {}).get(k, 1.0)}</td></tr>" for k, v in sorted(lg.items()))
    obs_txt = ""
    if st.get("obs_settled"):
        obs_txt = (f"<p>Rozliczone obserwacje-cienie: <b>{st['obs_settled']}</b> · Brier: model {st['brier_model']:.4f}, "
                   f"rynek {st['brier_market']:.4f}, mieszanka {st['brier_final']:.4f} (niżej = lepiej).</p>")
    params = json.dumps({k: cfg.get(k) for k in ("fees", "model", "blend", "rules")}, ensure_ascii=False, indent=1)

    page = f"""<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SZEKLE — agent bukmacherski</title>
<style>
:root{{--bg:#f6f6f4;--surface:#ffffff;--text:#191919;--muted:#666666;--line:#e3e3e0;--series:#257de0;--good:#0aac23;--bad:#dc3c3d}}
@media (prefers-color-scheme:dark){{:root{{--bg:#111;--surface:#191919;--text:#efefef;--muted:#9c9c9c;--line:#333;--series:#338ced}}}}
*{{box-sizing:border-box}} body{{margin:0;font:14px/1.5 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--text)}}
main{{max-width:1180px;margin:0 auto;padding:24px}} h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:16px;margin:28px 0 10px}}
h3{{font-size:14px;margin:18px 0 6px}} h4{{font-size:13px;margin:14px 0 4px}}
.muted{{color:var(--muted)}} .card{{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:16px;margin-bottom:14px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}}
.kpi{{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:12px 14px}}
.kl{{color:var(--muted);font-size:12px}} .kv{{font-size:22px;font-weight:600;margin:2px 0}} .ks{{color:var(--muted);font-size:12px}}
table{{width:100%;border-collapse:collapse;font-size:13px}} th,td{{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--muted);font-weight:500}} td.num{{text-align:right;font-variant-numeric:tabular-nums}}
code{{font-size:12px}} pre{{font-size:12px;overflow:auto}} ul{{margin:4px 0 8px;padding-left:20px}}
.chartwrap{{position:relative}} svg{{width:100%;height:auto;display:block}}
.line{{fill:none;stroke:var(--series);stroke-width:2;stroke-linejoin:round}} .grid{{stroke:var(--line);stroke-width:1}}
.base{{stroke:var(--muted);stroke-dasharray:4 4;stroke-width:1}} .tick{{fill:var(--muted);font-size:11px}}
.cross{{stroke:var(--muted);stroke-width:1}} .dot{{fill:var(--series);stroke:var(--surface);stroke-width:2}}
.tip{{position:absolute;background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:6px 8px;font-size:12px;pointer-events:none;white-space:nowrap}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:14px}} @media(max-width:800px){{.grid2{{grid-template-columns:1fr}}}}
.scroll{{max-height:520px;overflow:auto}}
</style></head><body><main>
<h1>SZEKLE — autonomiczny agent bukmacherski</h1>
<div class="muted">Wirtualna waluta, start 100 SZ · aktualizacja {agent.local_now():%Y-%m-%d %H:%M} · obserwator tylko patrzy</div>
<h2>Stan</h2><div class="kpis">{kpi_html}</div>
<h2>Kapitał w czasie</h2><div class="card">{_chart(_equity_series(led), led['start_bankroll'])}</div>
<h2>Otwarte zakłady</h2><div class="card">{_bet_rows(st['open'])}</div>
<h2>Dzisiejsza selekcja ({cand.get('date', '—')})</h2>
<div class="card"><p>Mecze w oknie: <b>{cand.get('fixtures', 0)}</b> · ocenione selekcje: <b>{cand.get('evaluated', 0)}</b> ·
propozycje: <b>{len(cand.get('picks', []))}</b> · próg opłacalności po opłatach: kurs × p ≥ <b>{be}</b></p>
<h3>Najbliżej progu (odrzucone)</h3>{near_html}</div>
<h2>Rozliczone zakłady</h2><div class="card scroll">{_bet_rows(settled)}</div>
<div class="grid2">
<div><h2>Retrospektywa</h2><div class="card scroll">{_md(retro) or "<p class='muted'>Jeszcze nic nie rozliczono.</p>"}</div></div>
<div><h2>Zmiany algorytmu</h2><div class="card scroll">{_md(changelog) or "<p class='muted'>Brak.</p>"}</div></div>
</div>
<h2>Nauka z historii (walk-forward)</h2>
<div class="card"><p>Mecze testowe: <b>{learn.get('n_test', '—')}</b> · log-loss: rynek <b>{learn.get('logloss_market', '—')}</b>,
model <b>{learn.get('logloss_model', '—')}</b> · najlepsze parametry {learn.get('best', {})} · optymalna waga modelu 1X2 {learn.get('blend_opt_1x2', '—')}, O/U {learn.get('blend_opt_ou', '—')}</p>
{obs_txt}
<div class="grid2"><div><h3>Symulacja ROI wg progu EV (po podatku)</h3><table><tr><th>Próg</th><th>Zakłady</th><th>ROI</th></tr>{roi_rows}</table></div>
<div><h3>Ligi — waga modelu</h3><table><tr><th>Liga</th><th>n</th><th>w opt.</th><th>mnożnik</th></tr>{lg_rows}</table></div></div></div>
<h2>Aktualne parametry</h2><div class="card"><pre>{html.escape(params)}</pre></div>
</main></body></html>"""
    with open(os.path.join(root, "report.html"), "w", encoding="utf-8") as f:
        f.write(page)
    _status_md(root, led, cfg, st, cand, learn, agent)


def _status_md(root, led, cfg, st, cand, learn, agent):
    """STATUS.md — czytelny podgląd na GitHubie (repo jest źródłem prawdy w chmurze)."""
    def legs(b):
        return "<br>".join(f"{l['home']} – {l['away']}: **{l['label']}** @{l['odds']}"
                           + (f" ({l['score']})" if l.get("score") else "") for l in b["legs"])
    typ = {"single": "pojedynczy", "acca": "AKO", "explore": "eksploracyjny"}
    stat = {"open": "⏳", "won": "✅", "lost": "❌", "void": "↩️"}
    out = [f"# SZEKLE — stan agenta\n",
           f"_Aktualizacja: {agent.local_now():%Y-%m-%d %H:%M} (czas PL) · algorytm v{cfg.get('version')}_\n",
           "| Kapitał | Gotówka | W grze | Zysk | ROI | Bilans | Podatek zapłacony | CLV śr. |",
           "|---|---|---|---|---|---|---|---|",
           f"| **{st['equity']:.2f} SZ** | {st['bankroll']:.2f} | {st['open_stake']:.2f} | {st['profit']:+.2f} | "
           f"{st['roi']:+.1%} | {st['won']}W/{st['lost']}L/{st['void']}V | {st['tax_paid']:.2f} | "
           f"{'—' if st['clv'] is None else format(st['clv'], '+.1%')} |\n"]
    out.append(f"## Dzisiejsza selekcja ({cand.get('date', '—')})\n")
    out.append(f"Mecze w oknie: {cand.get('fixtures', 0)} · ocenione selekcje: {cand.get('evaluated', 0)} · "
               f"propozycje: {len(cand.get('picks', []))}\n")
    bets = sorted(led["bets"], key=lambda b: b["created"], reverse=True)[:30]
    if bets:
        out += ["## Zakłady (ostatnie 30)\n", "| | ID | Typ | Zdarzenie | Kurs | p | EV | Stawka | Wynik SZ |",
                "|---|---|---|---|---|---|---|---|---|"]
        for b in bets:
            res = "" if b["status"] == "open" else f"{(b['payout'] or 0) - b['stake']:+.2f}"
            out.append(f"| {stat[b['status']]} | {b['id']} | {typ.get(b['type'], b['type'])} | {legs(b)} | {b['odds']} | "
                       f"{b['p']:.2f} | {b['ev']:+.1%} | {b['stake']:.2f} | {res} |")
        out.append("")
    hist = led.get("algo_history", [])[-5:]
    if hist:
        out.append("## Ostatnie zmiany algorytmu\n")
        for h in reversed(hist):
            out.append(f"- **v{h['version']}** ({h['ts'][:10]}, {h['source']}): " +
                       "; ".join(f"`{c['key']}` {c['old']}→{c['new']}" for c in h["changes"][:6])
                       + (" …" if len(h["changes"]) > 6 else ""))
        out.append("")
    out.append("Szczegóły: [retrospektywa](journal/retrospektywa.md) · [komentarze agenta](journal/komentarz.md) · "
               "[changelog](journal/changelog.md) · pełny panel: `report.html` (pobierz i otwórz w przeglądarce)\n")
    with open(os.path.join(root, "STATUS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
