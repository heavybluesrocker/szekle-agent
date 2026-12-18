# SZEKLE — stan agenta

_Aktualizacja: 2026-12-19 00:53 (czas PL) · algorytm v6_

| Kapitał | Gotówka | W grze | Zysk | ROI | Bilans | Podatek zapłacony | CLV śr. |
|---|---|---|---|---|---|---|---|
| **99.92 SZ** | 99.92 | 0.00 | -0.08 | -2.7% | 2W/1L/0V | 0.36 | -1.8% |

## Dzisiejsza selekcja (2026-12-18)

Mecze w oknie: 12 · ocenione selekcje: 77 · propozycje: 1

## Zakłady (ostatnie 30)

| | ID | Typ | Zdarzenie | Kurs | p | EV | Stawka | Wynik SZ |
|---|---|---|---|---|---|---|---|---|
| ❌ | B0003 | eksploracyjny | 1. FC Nürnberg – VfL Osnabruck: **Poniżej 3.5 gola** @1.556 (2:2) | 1.556 | 0.63 | -14.9% | 1.00 | -1.00 |
| ✅ | B0002 | eksploracyjny | Atromitos – AEK Athens: **2 — wygrana AEK Athens** @1.476 (0:3) | 1.476 | 0.66 | -14.7% | 1.00 | +0.29 |
| ✅ | B0001 | eksploracyjny | Hull City – Tottenham Hotspur: **Poniżej 2.5 gola** @1.87 (2:0) | 1.87 | 0.57 | -7.2% | 1.00 | +0.63 |

## Ostatnie zmiany algorytmu

- **v6** (2026-12-18, nauka z historii): `blend.1x2` 0.018→0.009; `blend.ou` 0.228→0.239; `blend.ah` 0.015→0.007
- **v5** (2026-12-17, nauka z historii): `blend.1x2` 0.037→0.018; `blend.ou` 0.207→0.228; `blend.ah` 0.031→0.015; `league_weight.F2` 0.52→0.53
- **v4** (2026-12-16, nauka z historii): `blend.1x2` 0.075→0.037; `blend.ou` 0.213→0.207; `blend.ah` 0.062→0.031
- **v3** (2026-12-15, nauka z historii): `blend.1x2` 0.15→0.075; `blend.ou` 0.225→0.213; `blend.ah` 0.125→0.062; `league_weight.D2` 0.0→0.86; `league_weight.F2` 0.0→0.52; `league_weight.D1` 2.0→0.29
- **v2** (2026-12-14, nauka z historii): `model.half_life_days` 240→120; `model.shrink_k` 3.0→0.5; `blend.1x2` 0.3→0.15; `blend.ou` 0.3→0.225; `blend.ah` 0.25→0.125; `league_weight.B1` 1.0→0.0 …

Szczegóły: [retrospektywa](journal/retrospektywa.md) · [komentarze agenta](journal/komentarz.md) · [changelog](journal/changelog.md) · pełny panel: `report.html` (pobierz i otwórz w przeglądarce)
