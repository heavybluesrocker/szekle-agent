#!/usr/bin/env python3
"""
SZEKLE — autonomiczny agent bukmacherski operujący wirtualną walutą (szekle).

Źródła danych (bez kluczy API):
  * football-data.co.uk  — historia wyników, xG i kursów (otwarcia + zamknięcia) z 18 lig europejskich
                           + 11 lig dodatkowych (tylko wyniki i kursy zamknięcia 1X2)
  * ESPN public API      — codzienny terminarz, bieżące kursy (DraftKings: 1X2, O/U, handicap), wyniki

Komendy:
  settle   — rozlicza otwarte zakłady + obserwacje, pisze retrospektywę, koryguje algorytm
  learn    — walk-forward backtest na historii -> dobór hiperparametrów modelu i progów
  pick     — wybiera kandydatów na dziś (state/candidates.json)
  place    — stawia kandydatów (uwzględnia weta z researchu: state/research_YYYY-MM-DD.json)
  run      — settle + learn + pick + place (tryb w pełni automatyczny, bez researchu)
  status   — podsumowanie
  tune     — ręczna (przez agenta LLM) zmiana parametru w granicach bezpieczeństwa
  report   — generuje report.html
"""
import argparse, csv, datetime as dt, difflib, io, json, math, os, sys, time, unicodedata
import urllib.request
import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "data", "cache")
STATE = os.path.join(ROOT, "state")
JOURNAL = os.path.join(ROOT, "journal")
CONFIG_PATH = os.path.join(ROOT, "config.json")
LEDGER_PATH = os.path.join(STATE, "ledger.json")
ALIAS_PATH = os.path.join(STATE, "aliases.json")
CAND_PATH = os.path.join(STATE, "candidates.json")
LEARN_PATH = os.path.join(STATE, "learn_report.json")
RETRO_MD = os.path.join(JOURNAL, "retrospektywa.md")
CHANGELOG_MD = os.path.join(JOURNAL, "changelog.md")
for d in (CACHE, STATE, JOURNAL):
    os.makedirs(d, exist_ok=True)

# fd code -> (espn slug, nazwa)
LEAGUES = {
    "E0": ("eng.1", "Premier League"), "E1": ("eng.2", "Championship"), "E2": ("eng.3", "League One"),
    "E3": ("eng.4", "League Two"), "SC0": ("sco.1", "Scottish Premiership"), "D1": ("ger.1", "Bundesliga"),
    "D2": ("ger.2", "2. Bundesliga"), "I1": ("ita.1", "Serie A"), "I2": ("ita.2", "Serie B"),
    "SP1": ("esp.1", "LaLiga"), "SP2": ("esp.2", "LaLiga 2"), "F1": ("fra.1", "Ligue 1"), "F2": ("fra.2", "Ligue 2"),
    "N1": ("ned.1", "Eredivisie"), "B1": ("bel.1", "Jupiler Pro League"), "P1": ("por.1", "Liga Portugal"),
    "T1": ("tur.1", "Süper Lig"), "G1": ("gre.1", "Super League Greece"),
}
# Ligi dodatkowe (football-data /new/*.csv): bez xG, bez kursów otwarcia i bez kursów na gole.
# Waga modelu = 0 (decydują same kursy), dopóki obserwacje na żywo nie pokażą, że model tam pomaga.
EXTRA_LEAGUES = {
    "ARG": ("arg.1", "Liga Profesional (Argentyna)"), "AUT": ("aut.1", "Bundesliga (Austria)"),
    "BRA": ("bra.1", "Série A (Brazylia)"), "CHN": ("chn.1", "Super League (Chiny)"),
    "DNK": ("den.1", "Superliga (Dania)"), "JPN": ("jpn.1", "J1 League (Japonia)"),
    "MEX": ("mex.1", "Liga MX (Meksyk)"), "NOR": ("nor.1", "Eliteserien (Norwegia)"),
    "RUS": ("rus.1", "Premier Liga (Rosja)"), "SWE": ("swe.1", "Allsvenskan (Szwecja)"),
    "USA": ("usa.1", "MLS (USA)"),
}
LEAGUES.update(EXTRA_LEAGUES)
EXTRA_MIN_MATCHES = 75      # od tylu meczów z obserwacjami O/U liga(i) dodatkowa może dostać wagę modelu

DEFAULT_CONFIG = {
    "version": 1,
    "currency": "SZEKLE",
    "start_bankroll": 100.0,
    # Model kosztów (polski model bukmacherski + prowizja operatora)
    "fees": {
        "tax_on_stake": 0.12,          # podatek od gier: 12% stawki (stawka efektywna = 88%)
        "commission_on_net_win": 0.02,  # prowizja operatora: 2% od wygranej netto
        "win_tax": 0.10,               # podatek od wygranej ...
        "win_tax_threshold": 2280.0,   # ... gdy wypłata > 2280
    },
    "model": {"half_life_days": 240, "xg_weight": 0.5, "shrink_k": 3.0, "dc_rho": -0.06, "max_goals": 10},
    # waga modelu w mieszance model/rynek (reszta = rynek po usunięciu marży)
    "blend": {"1x2": 0.30, "ou": 0.30, "ah": 0.25},
    "league_weight": {},
    "rules": {
        "min_ev": 0.04,               # min. oczekiwany zwrot PO podatku i prowizji
        "min_prob": 0.25,             # unikamy długich strzałów (favourite-longshot bias)
        "min_odds": 1.30, "max_odds": 5.0,
        "max_disagreement": 0.15,     # |p_model - p_rynek| większe => model czegoś nie wie
        "min_lead_minutes": 45,
        "kelly_fraction": 0.25,
        "max_stake_pct": 0.05, "max_daily_exposure_pct": 0.20,
        "min_stake": 1.0, "stake_step": 0.5,
        "max_bets_per_day": 5,
        "acca_enabled": True, "acca_max_legs": 3, "acca_min_leg_edge": 0.03,
        "acca_min_leg_prob": 0.40, "acca_max_stake_pct": 0.03,
        "disabled_markets": [],
        # eksploracja: gdy brak typów z dodatnim EV po podatku, 1 minimalny zakład dziennie na selekcję
        # najbliższą uczciwej ceny — płatna "nauka" zbierająca dane live (koszt jawnie raportowany)
        "explore_stake_pct": 0.01, "explore_min_edge": -0.03,
    },
    # granice, w których algorytm (i agent LLM) może sam zmieniać parametry
    "bounds": {
        "rules.min_ev": [0.02, 0.15], "rules.min_prob": [0.15, 0.50], "rules.max_odds": [2.0, 8.0],
        "rules.min_odds": [1.15, 2.0], "rules.max_disagreement": [0.05, 0.25],
        "rules.kelly_fraction": [0.05, 0.35], "rules.max_stake_pct": [0.01, 0.08],
        "rules.max_daily_exposure_pct": [0.05, 0.30], "rules.max_bets_per_day": [0, 10],
        "rules.acca_min_leg_edge": [0.0, 0.10], "rules.acca_min_leg_prob": [0.25, 0.70],
        "rules.acca_max_stake_pct": [0.0, 0.05], "rules.acca_max_legs": [2, 4],
        "blend.1x2": [0.0, 0.8], "blend.ou": [0.0, 0.8], "blend.ah": [0.0, 0.8],
        # decyzja użytkownika (18.12.2026): zakłady eksploracyjne mają zostać — automat ich nie wyłączy
        "rules.explore_stake_pct": [0.01, 0.02], "rules.explore_min_edge": [-0.08, -0.03],
        "model.half_life_days": [60, 720], "model.shrink_k": [0.0, 10.0], "model.xg_weight": [0.0, 1.0], "model.dc_rho": [-0.15, 0.05],
    },
}

UTC = dt.timezone.utc
try:  # agent działa w chmurze (UTC) — doba liczona zawsze wg czasu polskiego
    from zoneinfo import ZoneInfo
    LOCAL_TZ = ZoneInfo("Europe/Warsaw")
except Exception:
    LOCAL_TZ = None


def local_now():
    return dt.datetime.now(LOCAL_TZ) if LOCAL_TZ else dt.datetime.now().astimezone()


# ----------------------------------------------------------------------------- utils
def now_utc():
    return dt.datetime.now(UTC)


def local_today():
    return local_now().date()


def load_json(path, default):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return default


def save_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, default=str)
    os.replace(tmp, path)


def deep_merge(base, extra):
    out = json.loads(json.dumps(base))
    for k, v in extra.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config():
    cfg = load_json(CONFIG_PATH, {})
    cfg = deep_merge(DEFAULT_CONFIG, cfg)
    cfg["bounds"] = DEFAULT_CONFIG["bounds"]  # granice nie są modyfikowalne
    return cfg


def save_config(cfg):
    save_json(CONFIG_PATH, cfg)


def load_ledger(cfg):
    led = load_json(LEDGER_PATH, None)
    if led is None:
        led = {
            "bankroll": cfg["start_bankroll"], "start_bankroll": cfg["start_bankroll"], "peak": cfg["start_bankroll"],
            "created": now_utc().isoformat(), "bets": [], "observations": [], "vetoed": [],
            "history": [{"ts": now_utc().isoformat(), "bankroll": cfg["start_bankroll"], "event": "start"}],
            "algo_history": [], "placed_dates": [], "learned_dates": [], "alias_sync": {},
        }
    return led


def save_ledger(led):
    save_json(LEDGER_PATH, led)


def log(msg):
    print(f"[{local_now().strftime('%H:%M:%S')}] {msg}", flush=True)


def http_get(url, timeout=30, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (szekle-research-agent)"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa
            last = e
            time.sleep(1.5 * (i + 1))
    raise last


def r2(x):
    return round(float(x), 2)


def get_path(cfg, key):
    a, b = key.split(".")
    return cfg[a][b]


def set_path(cfg, key, val):
    a, b = key.split(".")
    cfg[a][b] = val


def clamp_param(cfg, key, val):
    lo, hi = cfg["bounds"][key]
    val = min(max(val, lo), hi)
    if isinstance(DEFAULT_CONFIG[key.split(".")[0]][key.split(".")[1]], int) and not isinstance(
            DEFAULT_CONFIG[key.split(".")[0]][key.split(".")[1]], bool):
        val = int(round(val))
    else:
        val = round(float(val), 4)
    return val


def apply_changes(cfg, led, changes, source):
    """changes: list of (key, new_value, reason). Zapisuje wersję algorytmu i changelog."""
    real = []
    for key, new, reason in changes:
        if key.startswith("league_weight."):
            lg = key.split(".", 1)[1]
            old = cfg["league_weight"].get(lg, 0.0 if lg in EXTRA_LEAGUES else 1.0)
            new = round(float(new), 3)
            if abs(old - new) < 1e-9:
                continue
            cfg["league_weight"][lg] = new
        elif key == "rules.disabled_markets":
            old = list(cfg["rules"]["disabled_markets"])
            if sorted(old) == sorted(new):
                continue
            cfg["rules"]["disabled_markets"] = list(new)
        else:
            old = get_path(cfg, key)
            new = clamp_param(cfg, key, new)
            if abs(float(old) - float(new)) < 1e-9:
                continue
            set_path(cfg, key, new)
        real.append({"key": key, "old": old, "new": new, "reason": reason})
    if not real:
        return []
    cfg["version"] += 1
    entry = {"version": cfg["version"], "ts": now_utc().isoformat(), "source": source, "changes": real}
    led["algo_history"].append(entry)
    save_config(cfg)
    with open(CHANGELOG_MD, "a", encoding="utf-8") as f:
        f.write(f"\n## v{cfg['version']} — {local_now().strftime('%Y-%m-%d %H:%M')} ({source})\n")
        for c in real:
            f.write(f"- `{c['key']}`: {c['old']} → **{c['new']}** — {c['reason']}\n")
    log(f"Algorytm zaktualizowany do v{cfg['version']} ({len(real)} zmian)")
    return real


# ----------------------------------------------------------------------------- fees / money
def payout(stake, odds, fees):
    eff = stake * (1 - fees["tax_on_stake"])
    pay = eff * odds
    pay -= fees["commission_on_net_win"] * max(0.0, pay - eff)
    if pay > fees["win_tax_threshold"]:
        pay -= fees["win_tax"] * pay
    return pay


def unit_return(odds, fees):
    """wypłata netto z 1 szekla przy wygranej (bez progu podatku od wygranej)."""
    eff = 1 - fees["tax_on_stake"]
    pay = eff * odds
    return pay - fees["commission_on_net_win"] * max(0.0, pay - eff)


def ev_after_fees(p, odds, fees):
    return p * unit_return(odds, fees) - 1.0


def kelly(p, odds, fees):
    b = unit_return(odds, fees) - 1.0
    if b <= 0:
        return 0.0
    return max(0.0, (p * b - (1 - p)) / b)


def breakeven_odds_factor(fees):
    return 1.0 / unit_return(1.0, fees) if unit_return(1.0, fees) > 0 else float("inf")


# ----------------------------------------------------------------------------- odds math
def american_to_decimal(s):
    if s is None:
        return None
    s = str(s).strip().upper()
    if s in ("", "OFF", "N/A"):
        return None
    if s == "EVEN":
        return 2.0
    try:
        v = float(s)
    except ValueError:
        return None
    if v == 0:
        return None
    return round(1 + v / 100.0, 4) if v > 0 else round(1 + 100.0 / abs(v), 4)


def devig(odds):
    """metoda potęgowa (power) — lepiej koryguje favourite-longshot bias niż proporcjonalna."""
    inv = np.array([1.0 / o for o in odds])
    if inv.sum() <= 1.0:
        return inv / inv.sum()
    lo, hi = 1.0, 10.0
    for _ in range(60):
        k = (lo + hi) / 2
        if (inv ** k).sum() > 1:
            lo = k
        else:
            hi = k
    p = inv ** ((lo + hi) / 2)
    return p / p.sum()


def is_half_line(x):
    return x is not None and abs((abs(x) * 2) % 2 - 1) < 1e-6


# ----------------------------------------------------------------------------- data: football-data.co.uk
def season_codes(today=None, n=3):
    today = today or local_today()
    start = today.year if today.month >= 7 else today.year - 1
    return [f"{(start - i) % 100:02d}{(start - i + 1) % 100:02d}" for i in range(n)]


def fd_file(code, season, max_age_h):
    path = os.path.join(CACHE, f"fd_{season}_{code}.csv")
    if os.path.exists(path) and time.time() - os.path.getmtime(path) < max_age_h * 3600:
        return path
    try:
        data = http_get(f"https://www.football-data.co.uk/mmz4281/{season}/{code}.csv")
        if b"HomeTeam" not in data[:500]:
            raise ValueError("nieoczekiwany format")
        with open(path, "wb") as f:
            f.write(data)
    except Exception as e:
        log(f"  ! football-data {season}/{code}: {e}")
        if not os.path.exists(path):
            return None
    return path


def fd_extra_file(code, max_age_h):
    path = os.path.join(CACHE, f"fd_extra_{code}.csv")
    if os.path.exists(path) and time.time() - os.path.getmtime(path) < max_age_h * 3600:
        return path
    try:
        data = http_get(f"https://www.football-data.co.uk/new/{code}.csv")
        if b"Home" not in data[:500] or b"HG" not in data[:500]:
            raise ValueError("nieoczekiwany format")
        with open(path, "wb") as f:
            f.write(data)
    except Exception as e:
        log(f"  ! football-data new/{code}: {e}")
        if not os.path.exists(path):
            return None
    return path


def load_extra(code, refresh_current=True):
    """Liga dodatkowa: jeden plik ze wszystkimi sezonami; bierzemy ostatnie 3 lata.
    o1x2/oou = None, więc te mecze nie wchodzą do backtestu i nie zmieniają wag lig głównych."""
    p = fd_extra_file(code, 12 if refresh_current else 24 * 400)
    if not p:
        return []
    text = open(p, "rb").read().decode("utf-8-sig", errors="replace")
    since = local_today() - dt.timedelta(days=3 * 365)
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        d = _date(r.get("Date") or "")
        if not d or d < since or not r.get("Home") or not r.get("Away"):
            continue
        hg, ag = _f(r, "HG"), _f(r, "AG")
        if hg is None or ag is None:
            continue
        rows.append({
            "league": code, "season": (r.get("Season") or "").strip(), "date": d,
            "home": r["Home"].strip(), "away": r["Away"].strip(), "hg": int(hg), "ag": int(ag),
            "hxg": None, "axg": None, "o1x2": None, "oou": None, "cou": None,
            "c1x2": _first(r, [("BFECH", "BFECD", "BFECA"), ("PSCH", "PSCD", "PSCA"),
                               ("AvgCH", "AvgCD", "AvgCA"), ("B365CH", "B365CD", "B365CA")]),
        })
    # sezony bywają kalendarzowe: najnowszy w pliku = bieżący, dalej kolejno wstecz
    last = {}
    for m in rows:
        last[m["season"]] = max(last.get(m["season"], m["date"]), m["date"])
    codes = dict(zip(sorted(last, key=last.get, reverse=True), season_codes()))
    for m in rows:
        m["season"] = codes.get(m["season"], "old")
    return rows


def _f(row, key):
    v = row.get(key)
    if v in (None, ""):
        return None
    try:
        return float(v)
    except ValueError:
        return None


def _first(row, groups):
    """Pierwszy kompletny i wiarygodny zestaw kursów (marża 0-20%; odrzuca uszkodzone kolumny, np. BFE)."""
    for g in groups:
        vals = [_f(row, k) for k in g]
        if all(v is not None and v > 1.0 for v in vals):
            over = sum(1.0 / v for v in vals)
            if 0.97 <= over <= 1.20:
                return vals
    return None


def _date(s):
    s = s.strip()
    for fmt in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def load_history(refresh_current=True):
    seasons = season_codes()
    rows = []
    for code in LEAGUES:
        if code in EXTRA_LEAGUES:
            rows += load_extra(code, refresh_current)
            continue
        for i, s in enumerate(seasons):
            p = fd_file(code, s, 12 if (i == 0 and refresh_current) else 24 * 400)
            if not p:
                continue
            text = open(p, "rb").read().decode("utf-8-sig", errors="replace")
            for r in csv.DictReader(io.StringIO(text)):
                if not r.get("HomeTeam") or r.get("FTHG") in (None, "") or r.get("FTAG") in (None, ""):
                    continue
                d = _date(r.get("Date", ""))
                if not d:
                    continue
                try:
                    hg, ag = int(float(r["FTHG"])), int(float(r["FTAG"]))
                except ValueError:
                    continue
                rows.append({
                    "league": code, "season": s, "date": d,
                    "home": r["HomeTeam"].strip(), "away": r["AwayTeam"].strip(), "hg": hg, "ag": ag,
                    "hxg": _f(r, "HxG"), "axg": _f(r, "AxG"),
                    "o1x2": _first(r, [("AvgH", "AvgD", "AvgA"), ("B365H", "B365D", "B365A"), ("PSH", "PSD", "PSA")]),
                    "c1x2": _first(r, [("BFECH", "BFECD", "BFECA"), ("PSCH", "PSCD", "PSCA"),
                                       ("AvgCH", "AvgCD", "AvgCA"), ("B365CH", "B365CD", "B365CA")]),
                    "oou": _first(r, [("Avg>2.5", "Avg<2.5"), ("B365>2.5", "B365<2.5"), ("P>2.5", "P<2.5")]),
                    "cou": _first(r, [("BFEC>2.5", "BFEC<2.5"), ("PC>2.5", "PC<2.5"), ("AvgC>2.5", "AvgC<2.5")]),
                })
    rows.sort(key=lambda x: x["date"])
    return rows


# ----------------------------------------------------------------------------- model (Dixon-Coles / Poisson, time-decay, xG blend)
class Ratings:
    def __init__(self, teams, A, D, M, H):
        self.idx = {t: i for i, t in enumerate(teams)}
        self.A, self.D, self.M, self.H = A, D, M, H

    def lambdas(self, home, away):
        ia, ib = self.idx.get(home), self.idx.get(away)
        Ah, Dh = (self.A[ia], self.D[ia]) if ia is not None else (0.85, 1.15)  # nieznany = beniaminek
        Aa, Da = (self.A[ib], self.D[ib]) if ib is not None else (0.85, 1.15)
        return self.M * self.H * Ah * Da, self.M * Aa * Dh

    def known(self, team):
        return team in self.idx


def fit_ratings(matches, ref_date, half_life, xg_w, k=3.0, iters=60):
    ms = [m for m in matches if m["date"] < ref_date]
    if len(ms) < 60:
        return None
    teams = sorted({m["home"] for m in ms} | {m["away"] for m in ms})
    ix = {t: i for i, t in enumerate(teams)}
    hi = np.array([ix[m["home"]] for m in ms])
    ai = np.array([ix[m["away"]] for m in ms])
    age = np.array([(ref_date - m["date"]).days for m in ms], dtype=float)
    w = 0.5 ** (age / half_life)
    hg = np.array([m["hg"] for m in ms], dtype=float)
    ag = np.array([m["ag"] for m in ms], dtype=float)
    hx = np.array([m["hxg"] if m["hxg"] is not None else np.nan for m in ms])
    ax = np.array([m["axg"] if m["axg"] is not None else np.nan for m in ms])
    has = ~np.isnan(hx) & ~np.isnan(ax)
    gh = np.where(has, (1 - xg_w) * hg + xg_w * np.nan_to_num(hx), hg)
    ga = np.where(has, (1 - xg_w) * ag + xg_w * np.nan_to_num(ax), ag)
    n = len(teams)
    A, D = np.ones(n), np.ones(n)
    M = max(0.5, (w * ga).sum() / w.sum())
    H = max(1.0, (w * gh).sum() / max(1e-9, (w * ga).sum()))
    for _ in range(iters):
        # atak
        num = np.bincount(hi, w * gh, n) + np.bincount(ai, w * ga, n)
        den = np.bincount(hi, w * M * H * D[ai], n) + np.bincount(ai, w * M * D[hi], n)
        prior = k * M * (1 + H) / 2
        A = (num + prior) / (den + prior)
        A /= np.exp(np.log(A).mean())
        # obrona (podatność)
        num = np.bincount(ai, w * gh, n) + np.bincount(hi, w * ga, n)
        den = np.bincount(ai, w * M * H * A[hi], n) + np.bincount(hi, w * M * A[ai], n)
        D = (num + prior) / (den + prior)
        D /= np.exp(np.log(D).mean())
        # poziom i przewaga gospodarzy
        H = (w * gh).sum() / max(1e-9, (w * M * A[hi] * D[ai]).sum())
        M = (w * (gh + ga)).sum() / max(1e-9, (w * (H * A[hi] * D[ai] + A[ai] * D[hi])).sum())
        H = (w * gh).sum() / max(1e-9, (w * M * A[hi] * D[ai]).sum())
    return Ratings(teams, A, D, M, H)


_FACT = np.array([math.factorial(i) for i in range(21)], dtype=float)


def score_matrix(lh, la, rho, G=10):
    i = np.arange(G + 1)
    ph = np.exp(-lh) * lh ** i / _FACT[: G + 1]
    pa = np.exp(-la) * la ** i / _FACT[: G + 1]
    M = np.outer(ph, pa)
    M[0, 0] *= max(0.0, 1 - lh * la * rho)
    M[0, 1] *= max(0.0, 1 + lh * rho)
    M[1, 0] *= max(0.0, 1 + la * rho)
    M[1, 1] *= max(0.0, 1 - rho)
    return M / M.sum()


def _mask(G, market, sel, line):
    h = np.arange(G + 1)[:, None]
    a = np.arange(G + 1)[None, :]
    if market == "1x2":
        return np.broadcast_to({"H": h > a, "D": h == a, "A": h < a}[sel], (G + 1, G + 1))
    if market == "ou":
        return ((h + a) > line) if sel == "O" else ((h + a) < line)
    if market == "ah":
        return ((h - a + line) > 0) if sel == "H" else ((a - h + line) > 0)
    raise ValueError(market)


def sel_prob(M, market, sel, line=None):
    return float(M[_mask(M.shape[0] - 1, market, sel, line)].sum())


def outcome(market, sel, line, hg, ag):
    if market == "1x2":
        return int({"H": hg > ag, "D": hg == ag, "A": hg < ag}[sel])
    if market == "ou":
        return int((hg + ag) > line) if sel == "O" else int((hg + ag) < line)
    if market == "ah":
        return int((hg - ag + line) > 0) if sel == "H" else int((ag - hg + line) > 0)
    raise ValueError(market)


SEL_LABEL = {("1x2", "H"): "1 (gospodarze)", ("1x2", "D"): "X (remis)", ("1x2", "A"): "2 (goście)"}


def describe(market, sel, line, home, away):
    if market == "1x2":
        return {"H": f"1 — wygrana {home}", "D": "X — remis", "A": f"2 — wygrana {away}"}[sel]
    if market == "ou":
        return f"{'Powyżej' if sel == 'O' else 'Poniżej'} {line} gola"
    if market == "ah":
        team = home if sel == "H" else away
        return f"Handicap {team} {line:+g}"
    return f"{market} {sel} {line}"


# ----------------------------------------------------------------------------- ESPN
def espn_scoreboard(slug, yyyymmdd):
    url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/scoreboard?dates={yyyymmdd}"
    return json.loads(http_get(url).decode("utf-8", errors="replace"))


def _odds_val(block, side):
    if not block or side not in block:
        return None, None
    s = block[side]
    for k in ("close", "current", "open"):
        if s.get(k) and s[k].get("odds") not in (None, ""):
            line = s[k].get("line")
            return american_to_decimal(s[k]["odds"]), line
    return None, None


def parse_espn_odds(c):
    olist = [x for x in (c.get("odds") or []) if isinstance(x, dict)]
    if not olist:
        return {}
    o = sorted(olist, key=lambda x: (x.get("provider") or {}).get("priority", 99))[0]
    out = {"provider": (o.get("provider") or {}).get("name", "?")}
    ml = o.get("moneyline")
    h, _ = _odds_val(ml, "home")
    d, _ = _odds_val(ml, "draw")
    a, _ = _odds_val(ml, "away")
    if not (h and d and a):
        h = american_to_decimal((o.get("homeTeamOdds") or {}).get("moneyLine"))
        a = american_to_decimal((o.get("awayTeamOdds") or {}).get("moneyLine"))
        d = american_to_decimal((o.get("drawOdds") or {}).get("moneyLine"))
    if h and d and a and min(h, d, a) > 1.0:
        out["1x2"] = {"H": h, "D": d, "A": a}
    tot = o.get("total")
    ov, ol = _odds_val(tot, "over")
    un, ul = _odds_val(tot, "under")
    try:
        line = float(str(ol).lstrip("ou")) if ol else (float(o["overUnder"]) if o.get("overUnder") else None)
    except ValueError:
        line = None
    if ov and un and line is not None and is_half_line(line):
        out["ou"] = {"line": line, "O": ov, "U": un}
    sp = o.get("pointSpread")
    hv, hl = _odds_val(sp, "home")
    av, al = _odds_val(sp, "away")
    try:
        hl = float(hl) if hl not in (None, "") else None
        al = float(al) if al not in (None, "") else None
    except ValueError:
        hl = al = None
    if hv and av and hl is not None and al is not None and is_half_line(hl) and abs(hl + al) < 1e-6:
        out["ah"] = {"H": hv, "A": av, "line_H": hl, "line_A": al}
    return out


def parse_espn_event(e, fd_code, slug):
    c = e["competitions"][0]
    comp = {t["homeAway"]: t for t in c["competitors"]}
    st = e["status"]["type"]

    def sc(t):
        try:
            return int(t.get("score"))
        except (TypeError, ValueError):
            return None

    return {
        "event_id": str(e["id"]), "league": fd_code, "slug": slug,
        "kickoff": dt.datetime.fromisoformat(e["date"].replace("Z", "+00:00")).isoformat(),
        "home": comp["home"]["team"]["displayName"], "away": comp["away"]["team"]["displayName"],
        "hs": sc(comp["home"]), "as": sc(comp["away"]),
        "state": st.get("state"), "completed": bool(st.get("completed")), "status": st.get("name"),
        "odds": parse_espn_odds(c),
    }


# ----------------------------------------------------------------------------- team-name mapping (ESPN -> football-data)
REPL = [("manchester", "man"), ("utd", "united"), ("nott m", "nottingham"), ("nottm", "nottingham"),
        ("saint", "st"), ("sankt", "st"), ("borussia", ""), ("1.", ""), ("&", " "), ("-", " ")]
STOP = {"fc", "afc", "cf", "sc", "cd", "ud", "sd", "ac", "ss", "ssc", "sv", "vfb", "vfl", "tsg", "fk", "sk", "bk",
        "rc", "rcd", "club", "de", "la", "calcio", "the", "and", "1899", "1846", "1904", "1909", "04", "05", "96", "98"}


def norm(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower().replace("'", "").replace(".", " ")
    for a, b in REPL:
        s = s.replace(a, b)
    toks = [t for t in s.split() if t not in STOP]
    return " ".join(toks)


def name_score(a, b):
    na, nb = norm(a), norm(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    ta, tb = set(na.split()), set(nb.split())
    if ta <= tb or tb <= ta:
        return 0.9
    return difflib.SequenceMatcher(None, na, nb).ratio()


def league_teams(hist, code):
    seasons = season_codes()[:2]
    cur = {m["home"] for m in hist if m["league"] == code and m["season"] == seasons[0]}
    cur |= {m["away"] for m in hist if m["league"] == code and m["season"] == seasons[0]}
    if len(cur) < 8:
        cur |= {m["home"] for m in hist if m["league"] == code and m["season"] == seasons[1]}
    return cur


def sync_aliases(hist, code, aliases):
    """Uczy się mapowania nazw porównując wyniki ESPN z wynikami football-data (ta sama data + ten sam wynik)."""
    slug = LEAGUES[code][0]
    ms = [m for m in hist if m["league"] == code and m["season"] == season_codes()[0]]
    dates = sorted({m["date"] for m in ms})[-6:]
    learned = 0
    for d in dates:
        try:
            sb = espn_scoreboard(slug, d.strftime("%Y%m%d"))
        except Exception:
            continue
        for e in sb.get("events", []):
            try:
                ev = parse_espn_event(e, code, slug)
            except Exception:
                continue
            if not ev["completed"] or ev["hs"] is None:
                continue
            cands = [m for m in ms if abs((m["date"] - d).days) <= 1 and m["hg"] == ev["hs"] and m["ag"] == ev["as"]]
            if not cands:
                continue
            best = max(cands, key=lambda m: name_score(ev["home"], m["home"]) + name_score(ev["away"], m["away"]))
            sc = name_score(ev["home"], best["home"]) + name_score(ev["away"], best["away"])
            if len(cands) == 1 or sc >= 0.9:
                aliases.setdefault(code, {})
                for en, fn in ((ev["home"], best["home"]), (ev["away"], best["away"])):
                    if code in EXTRA_LEAGUES and (en in aliases[code] or sc < 0.9):
                        continue  # aliasy lig dodatkowych są sprawdzone — nie nadpisujemy zgadywaniem
                    if aliases[code].get(en) != fn:
                        aliases[code][en] = fn
                        learned += 1
    return learned


def map_team(name, code, teams, aliases):
    a = aliases.get(code, {}).get(name)
    if a and a in teams:
        return a, 1.0
    best, bs = None, 0.0
    for t in teams:
        s = name_score(name, t)
        if s > bs:
            best, bs = t, s
    return (best, bs) if bs >= 0.8 else (None, bs)


# ----------------------------------------------------------------------------- evaluation of a fixture
def evaluate_fixture(fx, rat, cfg, fh, fa):
    """Zwraca listę ocenionych selekcji (wszystkie rynki z kursami)."""
    m = cfg["model"]
    lh, la = rat.lambdas(fh, fa)
    S = score_matrix(lh, la, m["dc_rho"], m["max_goals"])
    lw = cfg["league_weight"].get(fx["league"], 0.0 if fx["league"] in EXTRA_LEAGUES else 1.0)
    res = []
    od = fx["odds"]
    markets = []
    if "1x2" in od:
        sels = ["H", "D", "A"]
        markets.append(("1x2", [(s, None, od["1x2"][s]) for s in sels]))
    if "ou" in od:
        L = od["ou"]["line"]
        markets.append(("ou", [("O", L, od["ou"]["O"]), ("U", L, od["ou"]["U"])]))
    if "ah" in od:
        markets.append(("ah", [("H", od["ah"]["line_H"], od["ah"]["H"]), ("A", od["ah"]["line_A"], od["ah"]["A"])]))
    for mk, sels in markets:
        pm = devig([o for _, _, o in sels])
        w = cfg["blend"][mk] * lw
        for (s, line, o), pk in zip(sels, pm):
            p_model = sel_prob(S, mk, s, line)
            p_final = w * p_model + (1 - w) * float(pk)
            res.append({
                "event_id": fx["event_id"], "league": fx["league"], "kickoff": fx["kickoff"],
                "home": fx["home"], "away": fx["away"], "fd_home": fh, "fd_away": fa,
                "market": mk, "sel": s, "line": line, "odds": round(o, 3),
                "p_model": round(p_model, 4), "p_market": round(float(pk), 4), "p_final": round(p_final, 4),
                "ev": round(ev_after_fees(p_final, o, cfg["fees"]), 4),
                "edge_pre_tax": round(p_final * o - 1, 4),
                "lambda": [round(lh, 3), round(la, 3)],
                "label": describe(mk, s, line, fx["home"], fx["away"]),
            })
    return res


def passes_rules(c, cfg):
    r = cfg["rules"]
    why = []
    if c["market"] in r["disabled_markets"]:
        why.append("rynek wyłączony")
    if c["ev"] < r["min_ev"]:
        why.append(f"EV {c['ev']:+.1%} < {r['min_ev']:.0%}")
    if c["p_final"] < r["min_prob"]:
        why.append("za małe prawdopodobieństwo")
    if not (r["min_odds"] <= c["odds"] <= r["max_odds"]):
        why.append("kurs poza zakresem")
    if abs(c["p_model"] - c["p_market"]) > r["max_disagreement"]:
        why.append("model zbyt mocno odbiega od rynku (podejrzenie braku informacji)")
    return why


def round_stake(x, cfg):
    st = cfg["rules"]["stake_step"]
    return math.floor(x / st + 1e-9) * st


# ----------------------------------------------------------------------------- PICK
def cmd_pick(cfg, led, quiet=False):
    log("PICK: ładowanie historii i budowa modelu...")
    hist = load_history()
    aliases = load_json(ALIAS_PATH, {})
    now = now_utc()
    window_end = (local_now() + dt.timedelta(days=1)).replace(hour=7, minute=0, second=0, microsecond=0)
    min_ko = now + dt.timedelta(minutes=cfg["rules"]["min_lead_minutes"])
    # ligi dodatkowe (Japonia, Chiny) grają rano czasu polskiego, zanim ruszy jutrzejszy cykl
    window_end_extra = window_end.replace(hour=13)
    days = [local_today(), local_today() + dt.timedelta(days=1)]
    open_events = {l["event_id"] for b in led["bets"] if b["status"] == "open" for l in b["legs"]}
    obs_keys = {(o["event_id"], o["market"], o["sel"]) for o in led["observations"]}
    fixtures = []
    for code, (slug, lname) in LEAGUES.items():
        seen = set()
        for d in days:
            try:
                sb = espn_scoreboard(slug, d.strftime("%Y%m%d"))
            except Exception as e:
                log(f"  ! ESPN {slug} {d}: {e}")
                continue
            for e in sb.get("events", []):
                try:
                    fx = parse_espn_event(e, code, slug)
                except Exception as ex:
                    log(f"  ! nieczytelne zdarzenie ESPN {e.get('id')}: {ex}")
                    continue
                if fx["event_id"] in seen:
                    continue
                seen.add(fx["event_id"])
                ko = dt.datetime.fromisoformat(fx["kickoff"])
                if fx["state"] == "pre" and min_ko <= ko <= (
                        window_end_extra if code in EXTRA_LEAGUES else window_end).astimezone(UTC):
                    fixtures.append(fx)
    log(f"PICK: {len(fixtures)} meczów w oknie do {window_end:%Y-%m-%d %H:%M}")
    ratings = {}
    evaluated, candidates, unmapped = [], [], []
    alias_synced = set()
    for fx in fixtures:
        code = fx["league"]
        if code not in ratings:
            lm = [m for m in hist if m["league"] == code]
            ratings[code] = fit_ratings(lm, local_today() + dt.timedelta(days=1), cfg["model"]["half_life_days"],
                                        cfg["model"]["xg_weight"], cfg["model"]["shrink_k"])
        rat = ratings[code]
        if rat is None or not fx["odds"]:
            continue
        teams = league_teams(hist, code)
        fh, sh = map_team(fx["home"], code, teams, aliases)
        fa, sa = map_team(fx["away"], code, teams, aliases)
        if (fh is None or fa is None) and code not in alias_synced:
            alias_synced.add(code)
            n = sync_aliases(hist, code, aliases)
            save_json(ALIAS_PATH, aliases)
            if n:
                log(f"  nauczono {n} aliasów nazw drużyn dla {code}")
            fh, sh = map_team(fx["home"], code, teams, aliases)
            fa, sa = map_team(fx["away"], code, teams, aliases)
        if fh is None or fa is None or fh == fa:
            unmapped.append(f"{code}: {fx['home']} – {fx['away']}")
            continue
        if not (rat.known(fh) and rat.known(fa)):
            unmapped.append(f"{code}: brak historii {fh}/{fa}")
            continue
        sels = evaluate_fixture(fx, rat, cfg, fh, fa)
        for c in sels:
            c["reject"] = passes_rules(c, cfg)
            evaluated.append(c)
            if not c["reject"] and fx["event_id"] not in open_events:
                candidates.append(c)
    # jeden typ na mecz: najwyższe EV
    best = {}
    for c in candidates:
        if c["event_id"] not in best or c["ev"] > best[c["event_id"]]["ev"]:
            best[c["event_id"]] = c
    singles = sorted(best.values(), key=lambda c: c["ev"], reverse=True)[: cfg["rules"]["max_bets_per_day"]]
    # stawki — ułamkowe Kelly + limity
    bank = led["bankroll"]
    r = cfg["rules"]
    exposure_left = bank * r["max_daily_exposure_pct"] - sum(
        b["stake"] for b in led["bets"] if b["status"] == "open")
    picks = []
    for i, c in enumerate(singles):
        f = kelly(c["p_final"], c["odds"], cfg["fees"]) * r["kelly_fraction"]
        stake = round_stake(min(f, r["max_stake_pct"]) * bank, cfg)
        stake = min(stake, round_stake(max(0, exposure_left), cfg))
        if stake < r["min_stake"]:
            continue
        exposure_left -= stake
        picks.append({"id": f"S{i + 1}", "type": "single", "legs": [c], "odds": c["odds"], "p": c["p_final"],
                      "ev": c["ev"], "stake": stake, "kelly_raw": round(f / max(r["kelly_fraction"], 1e-9), 4)})
    # AKO — podatek 12% płacony raz od całego kuponu, przewagi nóg się mnożą
    acca = None
    if r["acca_enabled"] and r["acca_max_stake_pct"] > 0 and "acca" not in r["disabled_markets"]:
        legs_pool = {}
        for c in evaluated:
            if c["event_id"] in open_events or c["market"] in r["disabled_markets"]:
                continue
            if c["edge_pre_tax"] >= r["acca_min_leg_edge"] and c["p_final"] >= r["acca_min_leg_prob"] \
                    and abs(c["p_model"] - c["p_market"]) <= r["max_disagreement"] and c["odds"] <= r["max_odds"]:
                if c["event_id"] not in legs_pool or c["edge_pre_tax"] > legs_pool[c["event_id"]]["edge_pre_tax"]:
                    legs_pool[c["event_id"]] = c
        pool = sorted(legs_pool.values(), key=lambda c: c["edge_pre_tax"], reverse=True)[:8]
        from itertools import combinations
        bestacca = None
        for k in range(2, r["acca_max_legs"] + 1):
            for combo in combinations(pool, k):
                p = float(np.prod([c["p_final"] for c in combo]))
                o = float(np.prod([c["odds"] for c in combo]))
                e = ev_after_fees(p, o, cfg["fees"])
                if e >= r["min_ev"] and (bestacca is None or e > bestacca[2]):
                    bestacca = (combo, p, e, o)
        if bestacca:
            combo, p, e, o = bestacca
            f = kelly(p, o, cfg["fees"]) * r["kelly_fraction"]
            stake = round_stake(min(f, r["acca_max_stake_pct"]) * bank, cfg)
            stake = min(stake, round_stake(max(0, exposure_left), cfg))
            if stake >= r["min_stake"]:
                acca = {"id": "A1", "type": "acca", "legs": list(combo), "odds": round(o, 3), "p": round(p, 4),
                        "ev": round(e, 4), "stake": stake, "kelly_raw": round(f / max(r["kelly_fraction"], 1e-9), 4)}
                picks.append(acca)
    # eksploracja — tylko gdy nie ma żadnego typu z dodatnim EV
    if not picks and r["explore_stake_pct"] > 0 and "explore" not in r["disabled_markets"]:
        pool = [c for c in evaluated if c["event_id"] not in open_events
                and all(x.startswith("EV") for x in c["reject"]) and 0.30 <= c["p_final"] <= 0.80
                and c["edge_pre_tax"] >= r["explore_min_edge"]]
        if pool:
            c = max(pool, key=lambda c: c["edge_pre_tax"])
            stake = max(r["min_stake"], round_stake(r["explore_stake_pct"] * bank, cfg))
            if stake <= bank:
                picks.append({"id": "X1", "type": "explore", "legs": [c], "odds": c["odds"], "p": c["p_final"],
                              "ev": c["ev"], "stake": stake, "kelly_raw": 0.0})
    # obserwacje (zakłady-cienie) do uczenia: wszystkie ocenione selekcje
    new_obs = 0
    for c in evaluated:
        k = (c["event_id"], c["market"], c["sel"])
        if k in obs_keys:
            continue
        obs_keys.add(k)
        o = {kk: c[kk] for kk in ("event_id", "league", "kickoff", "home", "away", "fd_home", "fd_away", "market",
                                  "sel", "line", "odds", "p_model", "p_market", "p_final", "ev")}
        o.update({"status": "open", "algo_version": cfg["version"], "slug": LEAGUES[c["league"]][0]})
        led["observations"].append(o)
        new_obs += 1
    cand = {"date": str(local_today()), "created": now_utc().isoformat(), "algo_version": cfg["version"],
            "bankroll": bank, "fixtures": len(fixtures), "evaluated": len(evaluated), "picks": picks,
            "unmapped": unmapped,
            "near_misses": sorted([c for c in evaluated if c["reject"]], key=lambda c: c["ev"], reverse=True)[:10],
            "placed": False}
    save_json(CAND_PATH, cand)
    save_ledger(led)
    log(f"PICK: ocenione selekcje {len(evaluated)}, nowe obserwacje {new_obs}, propozycje: {len(picks)}")
    for p in picks:
        legs = " + ".join(f"{l['home']}–{l['away']}: {l['label']} @{l['odds']}" for l in p["legs"])
        log(f"  [{p['id']}] {legs} | kurs {p['odds']} p={p['p']:.2f} EV={p['ev']:+.1%} stawka {p['stake']} SZ")
    if unmapped:
        log(f"  (pominięte, brak mapowania/historii: {len(unmapped)})")
    return cand


# ----------------------------------------------------------------------------- PLACE
def cmd_place(cfg, led, research_path=None, only_if_needed=False):
    cand = load_json(CAND_PATH, None)
    today = str(local_today())
    if only_if_needed and today in led["placed_dates"]:
        log("PLACE: dziś już postawiono — nic do zrobienia")
        return
    if not cand or cand["date"] != today:
        log("PLACE: brak dzisiejszych kandydatów — uruchamiam PICK")
        cand = cmd_pick(cfg, led)
    if cand.get("placed"):
        log("PLACE: kandydaci już postawieni")
        return
    research_path = research_path or os.path.join(STATE, f"research_{today}.json")
    research = load_json(research_path, {"vetoes": [], "notes": ""})
    vetoes = {v["id"]: v.get("reason", "") for v in research.get("vetoes", [])}
    now = now_utc()
    placed = 0
    for p in cand["picks"]:
        if any(dt.datetime.fromisoformat(l["kickoff"]) <= now for l in p["legs"]):
            log(f"  [{p['id']}] pominięty — mecz już się rozpoczął")
            continue
        if p["id"] in vetoes:
            led["vetoed"].append({**p, "veto_reason": vetoes[p["id"]], "status": "open",
                                  "created": now.isoformat(), "algo_version": cand["algo_version"]})
            log(f"  [{p['id']}] WETO z researchu: {vetoes[p['id']]}")
            continue
        stake = min(p["stake"], led["bankroll"])
        if stake < cfg["rules"]["min_stake"]:
            continue
        bid = f"B{len(led['bets']) + 1:04d}"
        bet = {"id": bid, "type": p["type"], "created": now.isoformat(), "algo_version": cand["algo_version"],
               "stake": stake, "odds": p["odds"], "p": p["p"], "ev": p["ev"],
               "tax_paid": r2(stake * cfg["fees"]["tax_on_stake"]),
               "potential_payout": r2(payout(stake, p["odds"], cfg["fees"])),
               "legs": [{k: l[k] for k in ("event_id", "league", "kickoff", "home", "away", "fd_home", "fd_away",
                                            "market", "sel", "line", "odds", "p_model", "p_market", "p_final", "label")}
                        | {"slug": LEAGUES[l["league"]][0], "result": None} for l in p["legs"]],
               "research_note": research.get("notes", "")[:500], "status": "open", "payout": None}
        led["bets"].append(bet)
        led["bankroll"] = r2(led["bankroll"] - stake)
        placed += 1
        log(f"  POSTAWIONO {bid}: {stake} SZ @ {p['odds']} (podatek {bet['tax_paid']}, możliwa wypłata {bet['potential_payout']})")
    led["history"].append({"ts": now.isoformat(), "bankroll": led["bankroll"], "event": f"postawiono {placed}"})
    cand["placed"] = True
    save_json(CAND_PATH, cand)
    if today not in led["placed_dates"]:
        led["placed_dates"].append(today)
    save_ledger(led)
    log(f"PLACE: postawiono {placed} zakładów, saldo gotówki {led['bankroll']} SZ")


# ----------------------------------------------------------------------------- SETTLE
def fetch_event_result(slug, event_id, kickoff_iso, cache):
    ko = dt.datetime.fromisoformat(kickoff_iso)
    for d in (ko.date(), (ko - dt.timedelta(days=1)).date(), (ko + dt.timedelta(days=1)).date()):
        key = (slug, d)
        if key not in cache:
            try:
                cache[key] = espn_scoreboard(slug, d.strftime("%Y%m%d"))
            except Exception:
                cache[key] = {"events": []}
        for e in cache[key].get("events", []):
            if str(e["id"]) == str(event_id):
                return parse_espn_event(e, None, slug)
    return None


def leg_result(leg, ev):
    """None = jeszcze nie rozstrzygnięte; 'void' = odwołany; 1/0."""
    if ev is None:
        return None
    if ev["status"] in ("STATUS_POSTPONED", "STATUS_CANCELED", "STATUS_ABANDONED", "STATUS_FORFEIT"):
        return "void"
    if ev["completed"] and any(x in (ev["status"] or "") for x in ("AET", "PEN")):
        # zakłady dotyczą 90 minut: dogrywka/karne = remis w 1X2, dla goli i handicapu brak wyniku po 90 min
        return int(leg["sel"] == "D") if leg["market"] == "1x2" else "void"
    if ev["completed"] and ev["hs"] is not None:
        return outcome(leg["market"], leg["sel"], leg["line"], ev["hs"], ev["as"])
    return None


def closing_line(hist, leg):
    """CLV: porównanie wziętego kursu z kursem zamknięcia (football-data, BFE/Pinnacle/Avg)."""
    if leg["market"] not in ("1x2", "ou") or (leg["market"] == "ou" and leg["line"] != 2.5):
        return None
    ko = dt.datetime.fromisoformat(leg["kickoff"]).date()
    for m in hist:
        if m["league"] == leg["league"] and m["home"] == leg["fd_home"] and m["away"] == leg["fd_away"] \
                and abs((m["date"] - ko).days) <= 1:
            if leg["market"] == "1x2" and m["c1x2"]:
                fair = devig(m["c1x2"])[["H", "D", "A"].index(leg["sel"])]
            elif leg["market"] == "ou" and m["cou"]:
                fair = devig(m["cou"])[0 if leg["sel"] == "O" else 1]
            else:
                return None
            # kontrola sensowności: kurs zamknięcia nie może się różnić od kursu z chwili zakładu o >20 pp
            # (większa różnica = błąd danych źródła, np. zamienione kolumny gospodarz/gość)
            if abs(float(fair) - leg["p_market"]) > 0.20:
                return None
            return round(leg["odds"] * float(fair) - 1, 4)
    return None


def retro_entry(bet, cfg):
    lines = []
    head = {"won": "✅ WYGRANA", "lost": "❌ PRZEGRANA", "void": "↩️ ZWROT"}[bet["status"]]
    lines.append(f"### {bet['id']} — {head} ({bet['type']}, algorytm v{bet['algo_version']})")
    for l in bet["legs"]:
        res = l.get("score", "?")
        mark = {1: "✔", 0: "✘", "void": "↩"}.get(l["result"], "?")
        lines.append(f"- {mark} {l['home']} – {l['away']} **{res}** · {l['label']} @{l['odds']} · "
                     f"p_model {l['p_model']:.2f} / p_rynek {l['p_market']:.2f} / p_final {l['p_final']:.2f}"
                     + (f" · CLV {l['clv']:+.1%}" if l.get("clv") is not None else ""))
    profit = (bet["payout"] or 0) - bet["stake"]
    lines.append(f"- Stawka {bet['stake']} SZ (podatek {bet['tax_paid']}), wypłata {r2(bet['payout'] or 0)} SZ, "
                 f"wynik **{profit:+.2f} SZ**. EV przed meczem {bet['ev']:+.1%}.")
    # diagnoza
    diag = []
    p = bet["p"]
    if bet["status"] == "lost":
        if p >= 0.6:
            diag.append(f"Porażka mimo wysokiego p={p:.2f} — prawdopodobieństwo takiego wyniku wynosiło {1 - p:.0%}; "
                        "jedna obserwacja to szum, ale wpis trafia do kontroli kalibracji.")
        else:
            diag.append(f"Porażka w granicach wariancji (szansa porażki {1 - p:.0%}).")
        for l in bet["legs"]:
            if l["result"] == 0 and l["p_model"] - l["p_market"] > 0.08:
                diag.append(f"Model był wyraźnie bardziej optymistyczny niż rynek ({l['p_model']:.2f} vs "
                            f"{l['p_market']:.2f}) na {l['label']} — sygnał do sprawdzenia, czy rynek miał informacje, "
                            "których model nie ma (kontuzje, rotacja).")
    elif bet["status"] == "won":
        if p < 0.4:
            diag.append(f"Wygrana o niskim p={p:.2f} — nie należy z niej wnioskować o przewadze; liczy się CLV.")
        else:
            diag.append("Wygrana zgodna z oczekiwaniem modelu.")
    for l in bet["legs"]:
        if l.get("clv") is not None:
            diag.append(f"CLV {l['clv']:+.1%}: " + ("wzięliśmy lepszy kurs niż zamknięcie — dobry proces niezależnie "
                                                     "od wyniku." if l["clv"] > 0 else
                                                     "rynek poszedł przeciw nam — typ prawdopodobnie bez realnej przewagi."))
    if diag:
        lines.append("- Diagnoza: " + " ".join(diag))
    return "\n".join(lines) + "\n"


def review_algorithm(cfg, led):
    """Retrospektywna korekta algorytmu po rozstrzygnięciach (z zabezpieczeniami statystycznymi)."""
    changes = []
    notes = []
    r = cfg["rules"]
    settled = [b for b in led["bets"] if b["status"] in ("won", "lost")]
    # 1) drawdown -> zmniejszenie ryzyka; nowy szczyt -> powolny powrót
    bank_total = led["bankroll"] + sum(b["stake"] for b in led["bets"] if b["status"] == "open")
    led["peak"] = max(led.get("peak", led["start_bankroll"]), bank_total)
    dd = 1 - bank_total / led["peak"]
    if dd > 0.25:
        changes.append(("rules.kelly_fraction", r["kelly_fraction"] * 0.8,
                        f"obsunięcie kapitału {dd:.0%} od szczytu — ograniczam ryzyko"))
    elif dd < 0.02 and r["kelly_fraction"] < DEFAULT_CONFIG["rules"]["kelly_fraction"] and len(settled) >= 10:
        changes.append(("rules.kelly_fraction", min(DEFAULT_CONFIG["rules"]["kelly_fraction"],
                                                    r["kelly_fraction"] * 1.1),
                        "kapitał na szczycie — stopniowy powrót do bazowego Kelly"))
    # 2) kalibracja postawionych nóg
    legs = [(l["p_final"], l["result"]) for b in settled for l in b["legs"] if l["result"] in (0, 1)]
    if len(legs) >= 15:
        exp = sum(p for p, _ in legs)
        act = sum(y for _, y in legs)
        sd = math.sqrt(sum(p * (1 - p) for p, _ in legs))
        z = (act - exp) / max(sd, 1e-9)
        notes.append(f"Kalibracja nóg: oczekiwane {exp:.1f} trafień, rzeczywiste {act}, z={z:+.2f} (n={len(legs)}).")
        if z < -1.5:
            changes.append(("rules.min_ev", r["min_ev"] + 0.01, f"model przeszacowuje szanse (z={z:+.2f}) — wyższy próg EV"))
            for mk in ("1x2", "ou", "ah"):
                changes.append((f"blend.{mk}", cfg["blend"][mk] * 0.9, f"przeszacowanie (z={z:+.2f}) — więcej zaufania do rynku"))
        elif z > 1.5:
            notes.append("Trafień więcej niż oczekiwano — traktuję jako wariancję, bez rozluźniania progów.")
    # 3) CLV — najlepszy predyktor długoterminowego zysku
    clvs = [l["clv"] for b in settled for l in b["legs"] if l.get("clv") is not None][-40:]
    if len(clvs) >= 10:
        mc = float(np.mean(clvs))
        notes.append(f"Średnie CLV z {len(clvs)} nóg: {mc:+.2%}.")
        if mc < -0.02:
            changes.append(("rules.min_ev", r["min_ev"] + 0.01, f"ujemne CLV {mc:+.1%} — typy bez przewagi nad rynkiem"))
        elif mc > 0.02:
            changes.append(("rules.min_ev", r["min_ev"] - 0.005, f"dodatnie CLV {mc:+.1%} — przewaga potwierdzona rynkiem"))
    # 4) rynki: wyłącz rynek z wyraźnie złą kalibracją (min 12 nóg)
    disabled = list(r["disabled_markets"])
    for mk in ("1x2", "ou", "ah", "acca"):
        if mk == "acca":
            rows = [(b["p"], 1 if b["status"] == "won" else 0) for b in settled if b["type"] == "acca"]
        else:
            rows = [(l["p_final"], l["result"]) for b in settled if b["type"] == "single" for l in b["legs"]
                    if l["market"] == mk and l["result"] in (0, 1)]
        if len(rows) >= 12:
            exp = sum(p for p, _ in rows)
            act = sum(y for _, y in rows)
            z = (act - exp) / max(math.sqrt(sum(p * (1 - p) for p, _ in rows)), 1e-9)
            if z < -2.0 and mk not in disabled:
                disabled.append(mk)
                notes.append(f"Rynek {mk}: z={z:+.2f} na {len(rows)} zakładach — wyłączam.")
            elif z > -0.5 and mk in disabled:
                disabled.remove(mk)
    if sorted(disabled) != sorted(r["disabled_markets"]):
        changes.append(("rules.disabled_markets", disabled, "kontrola kalibracji per rynek"))
    # 5) wartość researchu: wetowane zakłady (hipotetyczny wynik)
    vet = [v for v in led["vetoed"] if v["status"] in ("won", "lost")]
    if vet:
        saved = sum(v["stake"] for v in vet if v["status"] == "lost") - sum(
            v.get("hyp_profit", 0) for v in vet if v["status"] == "won")
        notes.append(f"Weta z researchu: {len(vet)} rozstrzygniętych, bilans hipotetyczny {saved:+.2f} SZ "
                     f"({'research pomaga' if saved > 0 else 'research szkodzi / neutralny'}).")
    applied = apply_changes(cfg, led, changes, "retrospektywa") if changes else []
    return applied, notes


def cmd_settle(cfg, led):
    log("SETTLE: sprawdzanie wyników...")
    cache = {}
    now = now_utc()
    settled_now = []
    hist = None
    for b in led["bets"]:
        if b["status"] != "open":
            continue
        for l in b["legs"]:
            if l["result"] is not None:
                continue
            if dt.datetime.fromisoformat(l["kickoff"]) + dt.timedelta(minutes=110) > now:
                continue
            ev = fetch_event_result(l["slug"], l["event_id"], l["kickoff"], cache)
            res = leg_result(l, ev)
            if res is None and dt.datetime.fromisoformat(l["kickoff"]) + dt.timedelta(days=3) < now:
                res = "void"
            if res is not None:
                l["result"] = res
                if ev and ev["hs"] is not None:
                    l["score"] = f"{ev['hs']}:{ev['as']}"
        results = [l["result"] for l in b["legs"]]
        if any(x == 0 for x in results):
            b["status"], b["payout"] = "lost", 0.0
        elif all(x is not None for x in results):
            live = [l for l in b["legs"] if l["result"] != "void"]
            if not live:
                b["status"], b["payout"] = "void", b["stake"]
            else:
                o = float(np.prod([l["odds"] for l in live]))
                b["status"], b["payout"] = "won", r2(payout(b["stake"], o, cfg["fees"]))
        if b["status"] != "open":
            b["settled_at"] = now.isoformat()
            led["bankroll"] = r2(led["bankroll"] + b["payout"])
            settled_now.append(b)
    # weta i obserwacje
    for v in led["vetoed"]:
        if v["status"] != "open":
            continue
        rs = []
        for l in v["legs"]:
            if dt.datetime.fromisoformat(l["kickoff"]) + dt.timedelta(minutes=110) > now:
                rs.append(None)
                continue
            ev = fetch_event_result(LEAGUES[l["league"]][0], l["event_id"], l["kickoff"], cache)
            rs.append(leg_result(l, ev))
        if any(x == 0 for x in rs):
            v["status"] = "lost"
        elif all(x is not None for x in rs):
            v["status"] = "won"
            v["hyp_profit"] = r2(payout(v["stake"], v["odds"], cfg["fees"]) - v["stake"])
    n_obs = 0
    for o in led["observations"]:
        if o["status"] != "open" or dt.datetime.fromisoformat(o["kickoff"]) + dt.timedelta(minutes=110) > now:
            continue
        ev = fetch_event_result(o["slug"], o["event_id"], o["kickoff"], cache)
        res = leg_result(o, ev)
        if res is None and dt.datetime.fromisoformat(o["kickoff"]) + dt.timedelta(days=3) < now:
            res = "void"
        if res is not None:
            o["status"] = "void" if res == "void" else "settled"
            o["result"] = res
            n_obs += 1
    # CLV backfill (football-data publikuje kursy zamknięcia z opóźnieniem 1-4 dni)
    # przeliczamy CLV dla wszystkich nóg z ostatnich 21 dni — źródło poprawia dane z opóźnieniem
    need = [l for b in led["bets"] if b["status"] in ("won", "lost") for l in b["legs"]
            if l["market"] in ("1x2", "ou")
            and dt.datetime.fromisoformat(l["kickoff"]) > now - dt.timedelta(days=21)]
    if need:
        hist = load_history()
        for l in need:
            l["clv"] = closing_line(hist, l)
    if settled_now:
        with open(RETRO_MD, "a", encoding="utf-8") as f:
            f.write(f"\n## Rozliczenie {local_now():%Y-%m-%d %H:%M}\n\n")
            for b in settled_now:
                f.write(retro_entry(b, cfg) + "\n")
        applied, notes = review_algorithm(cfg, led)
        with open(RETRO_MD, "a", encoding="utf-8") as f:
            st = stats(led)
            f.write(f"**Stan po rozliczeniu:** saldo {st['bankroll']} SZ, zysk {st['profit']:+.2f} SZ, "
                    f"ROI {st['roi']:+.1%}, bilans {st['won']}W/{st['lost']}L.\n\n")
            for n in notes:
                f.write(f"- {n}\n")
            if applied:
                f.write(f"- **Korekta algorytmu → v{cfg['version']}:** " +
                        "; ".join(f"{c['key']} {c['old']}→{c['new']} ({c['reason']})" for c in applied) + "\n")
            else:
                f.write("- Brak podstaw statystycznych do zmiany algorytmu (za mała próba lub wyniki w normie).\n")
        led["history"].append({"ts": now.isoformat(), "bankroll": led["bankroll"],
                               "event": f"rozliczono {len(settled_now)}"})
    save_ledger(led)
    log(f"SETTLE: rozliczono {len(settled_now)} zakładów, {n_obs} obserwacji. Saldo {led['bankroll']} SZ")
    return settled_now


# ----------------------------------------------------------------------------- LEARN (walk-forward backtest)
def logloss(p, y):
    return -math.log(max(1e-9, p[y]))


def cmd_learn(cfg, led, weeks=10, force=False):
    today = str(local_today())
    if not force and today in led.get("learned_dates", []):
        log("LEARN: dziś już wykonano")
        return None
    log("LEARN: walk-forward backtest (to potrwa chwilę)...")
    t0 = time.time()
    hist = load_history()
    hist = [m for m in hist if m["league"] not in EXTRA_LEAGUES]  # bez kursów otwarcia — nie do backtestu
    end = max(m["date"] for m in hist)
    cutoffs = [end - dt.timedelta(days=7 * (weeks - i)) for i in range(weeks)]
    by_lg = {}
    for m in hist:
        by_lg.setdefault(m["league"], []).append(m)
    grid = [(hl, xw, kk) for hl in (120, 240, 480) for xw in (0.0, 0.5) for kk in (0.5, 3.0)]
    rho = cfg["model"]["dc_rho"]
    G = cfg["model"]["max_goals"]
    combo_rows = {}
    for hl, xw, kk in grid:
        rows = []
        for lg, ms in by_lg.items():
            for c in cutoffs:
                test = [m for m in ms if c <= m["date"] < c + dt.timedelta(days=7) and m["o1x2"]]
                if not test:
                    continue
                rat = fit_ratings([m for m in ms if m["date"] >= c - dt.timedelta(days=900)], c, hl, xw,
                                  kk, iters=40)
                if rat is None:
                    continue
                for m in test:
                    if not (rat.known(m["home"]) and rat.known(m["away"])):
                        continue
                    lh, la = rat.lambdas(m["home"], m["away"])
                    S = score_matrix(lh, la, rho, G)
                    pm = [sel_prob(S, "1x2", s) for s in "HDA"]
                    y = 0 if m["hg"] > m["ag"] else (1 if m["hg"] == m["ag"] else 2)
                    row = {"lg": lg, "pm": pm, "pk": list(devig(m["o1x2"])), "o": m["o1x2"], "y": y}
                    if m["oou"]:
                        po = sel_prob(S, "ou", "O", 2.5)
                        row.update({"pmo": [po, 1 - po], "pko": list(devig(m["oou"])), "oo": m["oou"],
                                    "yo": 0 if m["hg"] + m["ag"] > 2.5 else 1})
                    if m["c1x2"]:
                        row["pc"] = list(devig(m["c1x2"]))
                    rows.append(row)
        combo_rows[(hl, xw, kk)] = rows
    def ll_model(rows):
        return float(np.mean([logloss(r["pm"], r["y"]) for r in rows])) if rows else 9
    scores = {k: ll_model(v) for k, v in combo_rows.items()}
    best_k = min(scores, key=scores.get)
    rows = combo_rows[best_k]
    n = len(rows)
    ll_mkt = float(np.mean([logloss(r["pk"], r["y"]) for r in rows]))
    # waga modelu w mieszance — 1x2
    ws = [i / 20 for i in range(0, 17)]
    def ll_blend(rws, w, a="pm", b="pk", y="y"):
        return float(np.mean([logloss([w * x + (1 - w) * z for x, z in zip(r[a], r[b])], r[y]) for r in rws]))
    bl = {w: ll_blend(rows, w) for w in ws}
    w1 = min(bl, key=bl.get)
    rows_ou = [r for r in rows if "pmo" in r]
    blo = {w: ll_blend(rows_ou, w, "pmo", "pko", "yo") for w in ws} if rows_ou else {0.3: 0}
    wo = min(blo, key=blo.get)
    # obserwacje live (zakłady-cienie) — jeśli dość danych, łączymy z backtestem (waga x2)
    live = [o for o in led["observations"] if o.get("status") == "settled" and o["market"] in ("1x2", "ou")
            and o["league"] not in EXTRA_LEAGUES]
    live_note = ""
    def live_opt(mk):
        L = [o for o in live if o["market"] == mk]
        if len(L) < 150:
            return None, len(L)
        best, bv = None, 9
        for w in ws:
            v = float(np.mean([-math.log(max(1e-9, (w * o["p_model"] + (1 - w) * o["p_market"]) if o["result"] == 1
                                              else 1 - (w * o["p_model"] + (1 - w) * o["p_market"]))) for o in L]))
            if v < bv:
                best, bv = w, v
        return best, len(L)
    wl1, nl1 = live_opt("1x2")
    wlo, nlo = live_opt("ou")
    if wl1 is not None:
        m_live = nl1 / 3  # 3 obserwacje 1x2 = 1 mecz; mecze live ważone x2
        w1 = (n * w1 + 2 * m_live * wl1) / (n + 2 * m_live)
        live_note += f" live1x2 w={wl1} (n={nl1})"
    if wlo is not None:
        wo = (len(rows_ou) * wo + nlo * wlo) / (len(rows_ou) + nlo)  # 2 obserwacje = 1 mecz, waga x2
        live_note += f" liveOU w={wlo} (n={nlo})"
    # wagi lig
    lw = {}
    lg_report = {}
    for lg in by_lg:
        R = [r for r in rows if r["lg"] == lg]
        if len(R) < 30:
            continue
        blL = {w: ll_blend(R, w) for w in ws}
        wL = min(blL, key=blL.get)
        wL_shr = (len(R) * wL + 200 * w1) / (len(R) + 200)  # ściąganie do średniej (mała próba)
        imp = float(np.mean([logloss(r["pk"], r["y"]) for r in R])) - blL[wL]
        lg_report[lg] = {"n": len(R), "improvement": round(imp, 4), "w_opt": wL, "w_shrunk": round(wL_shr, 3)}
        lw[lg] = round(min(2.0, wL_shr / max(w1, 0.05)), 2)
    # ligi dodatkowe — tylko obserwacje O/U na żywo, łącznie; mocne ściąganie do zera (200 "pustych" meczów)
    ex = [o for o in led["observations"] if o.get("status") == "settled" and o["market"] == "ou"
          and o["league"] in EXTRA_LEAGUES and o["sel"] == "O"]
    extra_rep = {"n": len(ex), "min_n": EXTRA_MIN_MATCHES, "w_opt": None, "weight": 0.0}
    if len(ex) >= EXTRA_MIN_MATCHES:
        exr = [{"pm": [o["p_model"], 1 - o["p_model"]], "pk": [o["p_market"], 1 - o["p_market"]],
                "y": 0 if o["result"] == 1 else 1} for o in ex]
        blx = {w: ll_blend(exr, w) for w in ws}
        wx = min(blx, key=blx.get)
        wt = round(min(1.0, len(ex) * wx / (len(ex) + 200) / max(wo, 0.05)), 2)
        extra_rep.update({"w_opt": wx, "weight": wt, "improvement": round(blx[0.0] - blx[wx], 4)})
    # symulacja ROI reguł zakładu na kursach przedmeczowych po podatku
    fees = cfg["fees"]
    r = cfg["rules"]
    roi_tab = {}
    for thr in (0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12):
        pnl, nb, clv = 0.0, 0, []
        for row in rows:
            wl = w1 * lw.get(row["lg"], 1.0)
            opts = []
            for i in range(3):
                p = wl * row["pm"][i] + (1 - wl) * row["pk"][i]
                o = row["o"][i]
                if r["min_odds"] <= o <= r["max_odds"] and p >= r["min_prob"] and \
                        abs(row["pm"][i] - row["pk"][i]) <= r["max_disagreement"]:
                    opts.append((ev_after_fees(p, o, fees), i, o, "y", p))
            if "pmo" in row:
                wl2 = wo * lw.get(row["lg"], 1.0)
                for i in range(2):
                    p = wl2 * row["pmo"][i] + (1 - wl2) * row["pko"][i]
                    o = row["oo"][i]
                    if r["min_odds"] <= o <= r["max_odds"] and p >= r["min_prob"] and \
                            abs(row["pmo"][i] - row["pko"][i]) <= r["max_disagreement"]:
                        opts.append((ev_after_fees(p, o, fees), i, o, "yo", p))
            if not opts:
                continue
            e, i, o, yk, p = max(opts)
            if e < thr:
                continue
            nb += 1
            pnl += (unit_return(o, fees) if row[yk] == i else 0) - 1
            if yk == "y" and "pc" in row:
                clv.append(o * row["pc"][i] - 1)
        roi_tab[thr] = {"n": nb, "roi": round(pnl / nb, 4) if nb else None,
                        "clv": round(float(np.mean(clv)), 4) if clv else None}
    # aktualizacja parametrów
    new_b1 = round(0.5 * cfg["blend"]["1x2"] + 0.5 * w1, 3)
    changes = [("model.half_life_days", best_k[0], f"walk-forward: najniższy log-loss modelu ({scores[best_k]:.4f})"),
               ("model.xg_weight", best_k[1], "walk-forward: najlepsza mieszanka gole/xG"),
               ("model.shrink_k", best_k[2], "walk-forward: najlepsza siła ściągania ratingów do średniej"),
               ("blend.1x2", round(0.5 * cfg["blend"]["1x2"] + 0.5 * w1, 3),
                f"optymalna waga modelu vs rynek = {w1:.2f}{live_note} (wygładzone 50/50)"),
               ("blend.ou", round(0.5 * cfg["blend"]["ou"] + 0.5 * wo, 3), f"optymalna waga O/U = {wo:.2f}"),
               ("blend.ah", round(0.5 * cfg["blend"]["ah"] + 0.5 * w1 * 0.8, 3), "AH: 80% wagi 1x2 (brak historii AH)")]
    for lg, v in lw.items():
        changes.append((f"league_weight.{lg}", v, f"backtest ligi {lg}: optymalna waga modelu {lg_report[lg]['w_opt']:.2f} "
                                                  f"(n={lg_report[lg]['n']}, Δlog-loss {lg_report[lg]['improvement']:+.4f}); "
                                                  f"mnożnik wagi ogólnej, efektywnie 1X2 ≈ {v * new_b1:.3f}"))
    if len(ex) >= EXTRA_MIN_MATCHES:
        for lg in EXTRA_LEAGUES:
            changes.append((f"league_weight.{lg}", extra_rep["weight"],
                            f"ligi dodatkowe: optymalna waga modelu O/U {extra_rep['w_opt']:.2f} z {len(ex)} meczów na żywo"))
    ok = [(t, v) for t, v in roi_tab.items() if v["n"] >= 40 and v["roi"] is not None]
    if ok:
        best_thr = max(ok, key=lambda tv: tv[1]["roi"])
        if best_thr[1]["roi"] > 0:
            target = best_thr[0]
            why = f"backtest: najlepszy ROI {best_thr[1]['roi']:+.1%} przy progu {target:.0%} (n={best_thr[1]['n']})"
        else:
            target = cfg["bounds"]["rules.min_ev"][1]
            why = (f"backtest: żaden próg nie daje zysku po podatku (najlepszy {best_thr[1]['roi']:+.1%}) — "
                   "podnoszę próg pojedynczych typów, preferowane AKO")
        changes.append(("rules.min_ev", round(0.5 * r["min_ev"] + 0.5 * max(target, 0.02), 3), why))
    applied = apply_changes(cfg, led, changes, "nauka z historii")
    rep = {"date": today, "secs": round(time.time() - t0, 1), "n_test": n, "grid_logloss": {f"{k[0]}d/xg{k[1]}/k{k[2]}": round(v, 4) for k, v in scores.items()},
           "best": {"half_life": best_k[0], "xg_weight": best_k[1], "shrink_k": best_k[2]}, "logloss_market": round(ll_mkt, 4),
           "logloss_model": round(scores[best_k], 4), "logloss_blend": round(bl[w1], 4) if w1 in bl else None,
           "blend_opt_1x2": w1, "blend_opt_ou": wo, "league": lg_report, "extra_leagues": extra_rep, "roi_by_threshold": {str(k): v for k, v in roi_tab.items()},
           "applied": applied, "breakeven_factor": round(breakeven_odds_factor(fees), 4)}
    save_json(LEARN_PATH, rep)
    led.setdefault("learned_dates", []).append(today)
    save_ledger(led)
    log(f"LEARN: {n} meczów testowych, log-loss rynek {ll_mkt:.4f} / model {scores[best_k]:.4f} / mieszanka "
        f"{bl.get(w1, 0):.4f}; najlepsze {best_k}; czas {rep['secs']}s")
    for t, v in roi_tab.items():
        log(f"   próg EV {t:.0%}: n={v['n']}, ROI={v['roi']}, CLV={v['clv']}")
    return rep


# ----------------------------------------------------------------------------- stats / status / tune
def stats(led):
    st = {"bankroll": led["bankroll"], "start": led["start_bankroll"]}
    bets = led["bets"]
    settled = [b for b in bets if b["status"] in ("won", "lost", "void")]
    st["open"] = [b for b in bets if b["status"] == "open"]
    st["open_stake"] = r2(sum(b["stake"] for b in st["open"]))
    st["equity"] = r2(led["bankroll"] + st["open_stake"])
    st["won"] = sum(1 for b in settled if b["status"] == "won")
    st["lost"] = sum(1 for b in settled if b["status"] == "lost")
    st["void"] = sum(1 for b in settled if b["status"] == "void")
    st["staked"] = r2(sum(b["stake"] for b in settled if b["status"] != "void"))
    st["returned"] = r2(sum(b["payout"] or 0 for b in settled if b["status"] != "void"))
    st["profit"] = r2(st["returned"] - st["staked"])
    st["roi"] = st["profit"] / st["staked"] if st["staked"] else 0.0
    st["tax_paid"] = r2(sum(b["tax_paid"] for b in bets if b["status"] != "void"))
    clv = [l["clv"] for b in settled for l in b["legs"] if l.get("clv") is not None]
    st["clv"] = float(np.mean(clv)) if clv else None
    st["exp_profit"] = r2(sum(b["ev"] * b["stake"] for b in settled if b["status"] != "void"))
    obs = [o for o in led["observations"] if o.get("status") == "settled"]
    st["obs_settled"] = len(obs)
    if obs:
        st["brier_final"] = float(np.mean([(o["p_final"] - o["result"]) ** 2 for o in obs]))
        st["brier_market"] = float(np.mean([(o["p_market"] - o["result"]) ** 2 for o in obs]))
        st["brier_model"] = float(np.mean([(o["p_model"] - o["result"]) ** 2 for o in obs]))
    return st


def cmd_status(cfg, led):
    st = stats(led)
    print(f"SZEKLE — algorytm v{cfg['version']}")
    print(f"  gotówka {st['bankroll']} SZ | w grze {st['open_stake']} SZ | kapitał {st['equity']} SZ (start {st['start']})")
    print(f"  bilans {st['won']}W/{st['lost']}L/{st['void']}V | zysk {st['profit']:+.2f} SZ | ROI {st['roi']:+.1%} "
          f"| podatek zapłacony {st['tax_paid']} SZ | CLV {st['clv']}")
    for b in st["open"]:
        print(f"  OTWARTY {b['id']}: " + " + ".join(f"{l['home']}–{l['away']} {l['label']} @{l['odds']}" for l in b["legs"])
              + f" | {b['stake']} SZ")


def cmd_tune(cfg, led, key, value, reason):
    if key not in cfg["bounds"]:
        raise SystemExit(f"Parametr {key} nie jest dostępny do strojenia. Dozwolone: {', '.join(cfg['bounds'])}")
    applied = apply_changes(cfg, led, [(key, float(value), reason)], "agent LLM (research)")
    save_ledger(led)
    print(json.dumps(applied, ensure_ascii=False))


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="SZEKLE — autonomiczny agent bukmacherski")
    ap.add_argument("cmd", choices=["settle", "learn", "pick", "place", "run", "status", "tune", "report"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--if-needed", action="store_true", help="place: tylko jeśli dziś nic nie postawiono")
    ap.add_argument("--reason", default="")
    a = ap.parse_args()
    cfg = load_config()
    if not os.path.exists(CONFIG_PATH):
        save_config(cfg)
    led = load_ledger(cfg)
    if a.cmd == "settle":
        cmd_settle(cfg, led)
    elif a.cmd == "learn":
        cmd_learn(cfg, led, force=a.force)
    elif a.cmd == "pick":
        cmd_pick(cfg, led)
    elif a.cmd == "place":
        cmd_place(cfg, led, only_if_needed=a.if_needed)
    elif a.cmd == "run":
        cmd_settle(cfg, led)
        cmd_learn(cfg, led, force=a.force)
        if not (a.if_needed and str(local_today()) in led["placed_dates"]):
            cmd_pick(cfg, led)
            cmd_place(cfg, led, only_if_needed=a.if_needed)
    elif a.cmd == "status":
        cmd_status(cfg, led)
    elif a.cmd == "tune":
        if len(a.args) != 2:
            raise SystemExit("użycie: tune <klucz> <wartość> --reason '...'")
        cmd_tune(cfg, led, a.args[0], a.args[1], a.reason or "bez uzasadnienia")
    try:
        import report
        report.build(ROOT)
    except Exception as e:  # raport nie może zablokować agenta
        log(f"(raport: {e})")
    if a.cmd != "status":
        cmd_status(cfg, led)


if __name__ == "__main__":
    main()
