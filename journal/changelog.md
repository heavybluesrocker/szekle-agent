
## v2 — 2026-12-14 12:17 (nauka z historii)
- `model.half_life_days`: 240 → **120** — walk-forward: najniższy log-loss modelu (0.9957)
- `model.shrink_k`: 3.0 → **0.5** — walk-forward: najlepsza siła ściągania ratingów do średniej
- `blend.1x2`: 0.3 → **0.15** — optymalna waga modelu vs rynek = 0.00 (wygładzone 50/50)
- `blend.ou`: 0.3 → **0.225** — optymalna waga O/U = 0.15
- `blend.ah`: 0.25 → **0.125** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 1.0 → **0.0** — backtest ligi B1: optymalna waga modelu 0.00 (n=54, Δlog-loss +0.0000)
- `league_weight.D2`: 1.0 → **0.0** — backtest ligi D2: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000)
- `league_weight.SC0`: 1.0 → **0.0** — backtest ligi SC0: optymalna waga modelu 0.00 (n=59, Δlog-loss +0.0000)
- `league_weight.E1`: 1.0 → **0.0** — backtest ligi E1: optymalna waga modelu 0.00 (n=141, Δlog-loss +0.0000)
- `league_weight.E2`: 1.0 → **0.0** — backtest ligi E2: optymalna waga modelu 0.00 (n=117, Δlog-loss +0.0000)
- `league_weight.E3`: 1.0 → **0.0** — backtest ligi E3: optymalna waga modelu 0.00 (n=119, Δlog-loss +0.0000)
- `league_weight.N1`: 1.0 → **2.0** — backtest ligi N1: optymalna waga modelu 0.70 (n=71, Δlog-loss +0.0075)
- `league_weight.P1`: 1.0 → **2.0** — backtest ligi P1: optymalna waga modelu 0.80 (n=54, Δlog-loss +0.0162)
- `league_weight.T1`: 1.0 → **2.0** — backtest ligi T1: optymalna waga modelu 0.40 (n=72, Δlog-loss +0.0029)
- `league_weight.SP1`: 1.0 → **0.0** — backtest ligi SP1: optymalna waga modelu 0.00 (n=83, Δlog-loss +0.0000)
- `league_weight.SP2`: 1.0 → **0.0** — backtest ligi SP2: optymalna waga modelu 0.00 (n=107, Δlog-loss +0.0000)
- `league_weight.E0`: 1.0 → **2.0** — backtest ligi E0: optymalna waga modelu 0.80 (n=90, Δlog-loss +0.0117)
- `league_weight.I2`: 1.0 → **0.0** — backtest ligi I2: optymalna waga modelu 0.00 (n=105, Δlog-loss +0.0000)
- `league_weight.F1`: 1.0 → **0.0** — backtest ligi F1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000)
- `league_weight.F2`: 1.0 → **0.0** — backtest ligi F2: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000)
- `league_weight.I1`: 1.0 → **0.0** — backtest ligi I1: optymalna waga modelu 0.00 (n=90, Δlog-loss +0.0000)
- `league_weight.G1`: 1.0 → **0.0** — backtest ligi G1: optymalna waga modelu 0.00 (n=54, Δlog-loss +0.0000)
- `league_weight.D1`: 1.0 → **2.0** — backtest ligi D1: optymalna waga modelu 0.70 (n=72, Δlog-loss +0.0054)

## v3 — 2026-12-15 09:08 (nauka z historii)
- `blend.1x2`: 0.15 → **0.075** — optymalna waga modelu vs rynek = 0.00 (wygładzone 50/50)
- `blend.ou`: 0.225 → **0.213** — optymalna waga O/U = 0.20
- `blend.ah`: 0.125 → **0.062** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.D2`: 0.0 → **0.86** — backtest ligi D2: optymalna waga modelu 0.15 (n=81, Δlog-loss +0.0001)
- `league_weight.F2`: 0.0 → **0.52** — backtest ligi F2: optymalna waga modelu 0.10 (n=71, Δlog-loss +0.0001)
- `league_weight.D1`: 2.0 → **0.29** — backtest ligi D1: optymalna waga modelu 0.05 (n=81, Δlog-loss +0.0000)

## v4 — 2026-12-16 05:30 (nauka z historii)
- `blend.1x2`: 0.075 → **0.037** — optymalna waga modelu vs rynek = 0.00 (wygładzone 50/50)
- `blend.ou`: 0.213 → **0.207** — optymalna waga O/U = 0.20
- `blend.ah`: 0.062 → **0.031** — AH: 80% wagi 1x2 (brak historii AH)

## v5 — 2026-12-17 15:00 (nauka z historii)
- `blend.1x2`: 0.037 → **0.018** — optymalna waga modelu vs rynek = 0.00 (wygładzone 50/50)
- `blend.ou`: 0.207 → **0.228** — optymalna waga O/U = 0.25
- `blend.ah`: 0.031 → **0.015** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.F2`: 0.52 → **0.53** — backtest ligi F2: optymalna waga modelu 0.10 (n=72, Δlog-loss +0.0001)

## v6 — 2026-12-18 12:27 (nauka z historii)
- `blend.1x2`: 0.018 → **0.009** — optymalna waga modelu vs rynek = 0.00 (wygładzone 50/50)
- `blend.ou`: 0.228 → **0.239** — optymalna waga O/U = 0.25
- `blend.ah`: 0.015 → **0.007** — AH: 80% wagi 1x2 (brak historii AH)

## 2026-12-18 — nowe ligi (decyzja użytkownika)
- Dodano 11 lig: Argentyna, Austria, Brazylia, Chiny, Dania, Japonia, Meksyk, Norwegia, Rosja, Szwecja, USA.
- Waga modelu w tych ligach = 0 (decydują same kursy), dopóki co najmniej 75 meczów z obserwacjami O/U nie pokaże, że model pomaga.
- Mecze zakończone dogrywką lub karnymi rozliczane są wg 90 minut: 1X2 jako remis, gole i handicap jako zwrot.

## v7 — 2026-12-19 06:40 (nauka z historii)
- `blend.1x2`: 0.009 → **0.004** — optymalna waga modelu vs rynek = 0.00 (wygładzone 50/50)
- `blend.ou`: 0.239 → **0.244** — optymalna waga O/U = 0.25
- `blend.ah`: 0.007 → **0.004** — AH: 80% wagi 1x2 (brak historii AH)

## v8 — 2026-12-20 06:34 (nauka z historii)
- `blend.1x2`: 0.004 → **0.031** — optymalna waga modelu vs rynek = 0.06 live1x2 w=0.5 (n=330) liveOU w=0.25 (n=220) (wygładzone 50/50)
- `blend.ou`: 0.244 → **0.247** — optymalna waga O/U = 0.25
- `blend.ah`: 0.004 → **0.025** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.0 → **0.76** — backtest ligi B1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000)
- `league_weight.D2`: 0.86 → **1.45** — backtest ligi D2: optymalna waga modelu 0.15 (n=81, Δlog-loss +0.0001)
- `league_weight.SC0`: 0.0 → **0.76** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000)
- `league_weight.E1`: 0.0 → **0.56** — backtest ligi E1: optymalna waga modelu 0.00 (n=157, Δlog-loss +0.0000)
- `league_weight.E2`: 0.0 → **0.61** — backtest ligi E2: optymalna waga modelu 0.00 (n=129, Δlog-loss +0.0000)
- `league_weight.E3`: 0.0 → **0.62** — backtest ligi E3: optymalna waga modelu 0.00 (n=124, Δlog-loss +0.0000)
- `league_weight.SP1`: 0.0 → **0.68** — backtest ligi SP1: optymalna waga modelu 0.00 (n=93, Δlog-loss +0.0000)
- `league_weight.SP2`: 0.0 → **0.65** — backtest ligi SP2: optymalna waga modelu 0.00 (n=110, Δlog-loss +0.0000)
- `league_weight.I2`: 0.0 → **0.62** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000)
- `league_weight.F1`: 0.0 → **0.71** — backtest ligi F1: optymalna waga modelu 0.00 (n=81, Δlog-loss +0.0000)
- `league_weight.F2`: 0.53 → **1.19** — backtest ligi F2: optymalna waga modelu 0.10 (n=72, Δlog-loss +0.0001)
- `league_weight.I1`: 0.0 → **0.67** — backtest ligi I1: optymalna waga modelu 0.00 (n=100, Δlog-loss +0.0000)
- `league_weight.G1`: 0.0 → **0.77** — backtest ligi G1: optymalna waga modelu 0.00 (n=61, Δlog-loss +0.0000)
- `league_weight.D1`: 0.29 → **0.96** — backtest ligi D1: optymalna waga modelu 0.05 (n=81, Δlog-loss +0.0001)

## v9 — 2026-12-21 07:10 (nauka z historii)
- `blend.1x2`: 0.031 → **0.036** — optymalna waga modelu vs rynek = 0.04 live1x2 w=0.25 (n=474) liveOU w=0.25 (n=316) (wygładzone 50/50)
- `blend.ou`: 0.247 → **0.248** — optymalna waga O/U = 0.25
- `blend.ah`: 0.025 → **0.029** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.76 → **0.61** — backtest ligi B1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000)
- `league_weight.D2`: 1.45 → **1.43** — backtest ligi D2: optymalna waga modelu 0.15 (n=81, Δlog-loss +0.0001)
- `league_weight.SC0`: 0.76 → **0.61** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000)
- `league_weight.E1`: 0.56 → **0.45** — backtest ligi E1: optymalna waga modelu 0.00 (n=157, Δlog-loss +0.0000)
- `league_weight.E2`: 0.61 → **0.49** — backtest ligi E2: optymalna waga modelu 0.00 (n=129, Δlog-loss +0.0000)
- `league_weight.E3`: 0.62 → **0.49** — backtest ligi E3: optymalna waga modelu 0.00 (n=124, Δlog-loss +0.0000)
- `league_weight.SP1`: 0.68 → **0.55** — backtest ligi SP1: optymalna waga modelu 0.00 (n=93, Δlog-loss +0.0000)
- `league_weight.SP2`: 0.65 → **0.52** — backtest ligi SP2: optymalna waga modelu 0.00 (n=110, Δlog-loss +0.0000)
- `league_weight.I2`: 0.62 → **0.5** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000)
- `league_weight.F1`: 0.71 → **0.57** — backtest ligi F1: optymalna waga modelu 0.00 (n=81, Δlog-loss +0.0000)
- `league_weight.F2`: 1.19 → **1.12** — backtest ligi F2: optymalna waga modelu 0.10 (n=72, Δlog-loss +0.0001)
- `league_weight.I1`: 0.67 → **0.53** — backtest ligi I1: optymalna waga modelu 0.00 (n=100, Δlog-loss +0.0000)
- `league_weight.G1`: 0.77 → **0.61** — backtest ligi G1: optymalna waga modelu 0.00 (n=61, Δlog-loss +0.0000)
- `league_weight.D1`: 0.96 → **0.86** — backtest ligi D1: optymalna waga modelu 0.05 (n=81, Δlog-loss +0.0001)

## v10 — 2026-12-22 07:59 (nauka z historii)
- `blend.1x2`: 0.036 → **0.043** — optymalna waga modelu vs rynek = 0.05 live1x2 w=0.3 (n=489) liveOU w=0.25 (n=326) (wygładzone 50/50)
- `blend.ou`: 0.248 → **0.207** — optymalna waga O/U = 0.17
- `blend.ah`: 0.029 → **0.034** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.61 → **0.75** — backtest ligi B1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.032
- `league_weight.D2`: 1.43 → **2.0** — backtest ligi D2: optymalna waga modelu 0.70 (n=81, Δlog-loss +0.0032); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.086
- `league_weight.SC0`: 0.61 → **0.75** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.032
- `league_weight.E1`: 0.45 → **0.56** — backtest ligi E1: optymalna waga modelu 0.00 (n=157, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.024
- `league_weight.E2`: 0.49 → **0.6** — backtest ligi E2: optymalna waga modelu 0.00 (n=129, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.026
- `league_weight.E3`: 0.49 → **1.38** — backtest ligi E3: optymalna waga modelu 0.10 (n=124, Δlog-loss +0.0002); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.059
- `league_weight.SP1`: 0.55 → **0.68** — backtest ligi SP1: optymalna waga modelu 0.00 (n=93, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.029
- `league_weight.SP2`: 0.52 → **0.63** — backtest ligi SP2: optymalna waga modelu 0.00 (n=113, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.027
- `league_weight.I2`: 0.5 → **0.62** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.027
- `league_weight.F1`: 0.57 → **0.73** — backtest ligi F1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.031
- `league_weight.F2`: 1.12 → **1.96** — backtest ligi F2: optymalna waga modelu 0.25 (n=64, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.084
- `league_weight.I1`: 0.53 → **0.66** — backtest ligi I1: optymalna waga modelu 0.00 (n=102, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.028
- `league_weight.G1`: 0.61 → **0.75** — backtest ligi G1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.032
- `league_weight.D1`: 0.86 → **0.71** — backtest ligi D1: optymalna waga modelu 0.00 (n=81, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.031

## v11 — 2026-12-23 07:28 (nauka z historii)
- `blend.1x2`: 0.043 → **0.042** — optymalna waga modelu vs rynek = 0.04 live1x2 w=0.25 (n=498) liveOU w=0.3 (n=332) (wygładzone 50/50)
- `blend.ou`: 0.207 → **0.191** — optymalna waga O/U = 0.18
- `league_weight.B1`: 0.75 → **0.64** — backtest ligi B1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.027
- `league_weight.SC0`: 0.75 → **0.64** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.027
- `league_weight.E1`: 0.56 → **0.47** — backtest ligi E1: optymalna waga modelu 0.00 (n=157, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.020
- `league_weight.E2`: 0.6 → **0.51** — backtest ligi E2: optymalna waga modelu 0.00 (n=129, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.021
- `league_weight.E3`: 1.38 → **1.28** — backtest ligi E3: optymalna waga modelu 0.10 (n=124, Δlog-loss +0.0002); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.054
- `league_weight.SP1`: 0.68 → **0.57** — backtest ligi SP1: optymalna waga modelu 0.00 (n=93, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.024
- `league_weight.SP2`: 0.63 → **0.54** — backtest ligi SP2: optymalna waga modelu 0.00 (n=113, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
- `league_weight.I2`: 0.62 → **0.52** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.022
- `league_weight.F1`: 0.73 → **0.62** — backtest ligi F1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.026
- `league_weight.F2`: 1.96 → **1.85** — backtest ligi F2: optymalna waga modelu 0.25 (n=64, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.078
- `league_weight.I1`: 0.66 → **0.56** — backtest ligi I1: optymalna waga modelu 0.00 (n=102, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.024
- `league_weight.G1`: 0.75 → **0.64** — backtest ligi G1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.027
- `league_weight.D1`: 0.71 → **0.6** — backtest ligi D1: optymalna waga modelu 0.00 (n=81, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.025

## v12 — 2026-12-24 07:39 (nauka z historii)
- `blend.1x2`: 0.042 → **0.046** — optymalna waga modelu vs rynek = 0.05 live1x2 w=0.3 (n=501) liveOU w=0.35 (n=334) (wygładzone 50/50)
- `blend.ou`: 0.191 → **0.187** — optymalna waga O/U = 0.18
- `blend.ah`: 0.034 → **0.037** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.64 → **0.76** — backtest ligi B1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.035
- `league_weight.SC0`: 0.64 → **0.76** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.035
- `league_weight.E1`: 0.47 → **0.56** — backtest ligi E1: optymalna waga modelu 0.00 (n=157, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.026
- `league_weight.E2`: 0.51 → **0.61** — backtest ligi E2: optymalna waga modelu 0.00 (n=129, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.028
- `league_weight.E3`: 1.28 → **1.37** — backtest ligi E3: optymalna waga modelu 0.10 (n=124, Δlog-loss +0.0002); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.063
- `league_weight.SP1`: 0.57 → **0.68** — backtest ligi SP1: optymalna waga modelu 0.00 (n=93, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.031
- `league_weight.SP2`: 0.54 → **0.64** — backtest ligi SP2: optymalna waga modelu 0.00 (n=113, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.029
- `league_weight.I2`: 0.52 → **0.62** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.029
- `league_weight.F1`: 0.62 → **0.74** — backtest ligi F1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.034
- `league_weight.F2`: 1.85 → **1.95** — backtest ligi F2: optymalna waga modelu 0.25 (n=64, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.090
- `league_weight.I1`: 0.56 → **0.66** — backtest ligi I1: optymalna waga modelu 0.00 (n=102, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.030
- `league_weight.G1`: 0.64 → **0.76** — backtest ligi G1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.035
- `league_weight.D1`: 0.6 → **0.71** — backtest ligi D1: optymalna waga modelu 0.00 (n=81, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.033

## v13 — 2026-12-25 07:53 (nauka z historii)
- `blend.1x2`: 0.046 → **0.048** — optymalna waga modelu vs rynek = 0.05 live1x2 w=0.3 (n=501) liveOU w=0.35 (n=334) (wygładzone 50/50)
- `blend.ou`: 0.187 → **0.206** — optymalna waga O/U = 0.23
- `blend.ah`: 0.037 → **0.039** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.E1`: 0.56 → **0.57** — backtest ligi E1: optymalna waga modelu 0.00 (n=149, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.027
- `league_weight.E3`: 1.37 → **2.0** — backtest ligi E3: optymalna waga modelu 0.20 (n=124, Δlog-loss +0.0006); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.096
- `league_weight.P1`: 2.0 → **1.94** — backtest ligi P1: optymalna waga modelu 0.25 (n=63, Δlog-loss +0.0008); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.093
- `league_weight.SP2`: 0.64 → **0.65** — backtest ligi SP2: optymalna waga modelu 0.00 (n=110, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.031
- `league_weight.F2`: 1.95 → **1.94** — backtest ligi F2: optymalna waga modelu 0.25 (n=63, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.093
- `league_weight.I1`: 0.66 → **0.67** — backtest ligi I1: optymalna waga modelu 0.00 (n=100, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.032

## v14 — 2026-12-26 07:33 (nauka z historii)
- `blend.1x2`: 0.048 → **0.049** — optymalna waga modelu vs rynek = 0.05 live1x2 w=0.3 (n=501) liveOU w=0.35 (n=334) (wygładzone 50/50)
- `blend.ou`: 0.206 → **0.216** — optymalna waga O/U = 0.23
- `blend.ah`: 0.039 → **0.04** — AH: 80% wagi 1x2 (brak historii AH)

## v15 — 2026-12-27 07:24 (nauka z historii)
- `blend.1x2`: 0.049 → **0.072** — optymalna waga modelu vs rynek = 0.10 live1x2 w=0.45 (n=663) liveOU w=0.35 (n=442) (wygładzone 50/50)
- `blend.ou`: 0.216 → **0.224** — optymalna waga O/U = 0.23
- `blend.ah`: 0.04 → **0.058** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.E3`: 2.0 → **1.42** — backtest ligi E3: optymalna waga modelu 0.20 (n=124, Δlog-loss +0.0006); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.102
- `league_weight.N1`: 2.0 → **1.46** — backtest ligi N1: optymalna waga modelu 0.25 (n=79, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.105
- `league_weight.P1`: 1.94 → **1.39** — backtest ligi P1: optymalna waga modelu 0.25 (n=63, Δlog-loss +0.0008); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.100
- `league_weight.F2`: 1.94 → **1.39** — backtest ligi F2: optymalna waga modelu 0.25 (n=63, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.100

## v16 — 2026-12-28 08:19 (nauka z historii)
- `blend.1x2`: 0.072 → **0.076** — optymalna waga modelu vs rynek = 0.08 live1x2 w=0.35 (n=717) liveOU w=0.3 (n=478) (wygładzone 50/50)
- `blend.ou`: 0.224 → **0.223** — optymalna waga O/U = 0.22
- `blend.ah`: 0.058 → **0.061** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.E3`: 1.42 → **1.58** — backtest ligi E3: optymalna waga modelu 0.20 (n=124, Δlog-loss +0.0006); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.120
- `league_weight.N1`: 1.46 → **1.61** — backtest ligi N1: optymalna waga modelu 0.25 (n=79, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.122
- `league_weight.P1`: 1.39 → **1.52** — backtest ligi P1: optymalna waga modelu 0.25 (n=63, Δlog-loss +0.0008); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.116
- `league_weight.F2`: 1.39 → **1.52** — backtest ligi F2: optymalna waga modelu 0.25 (n=63, Δlog-loss +0.0009); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.116

## v17 — 2026-12-29 08:37 (nauka z historii)
- `blend.1x2`: 0.076 → **0.079** — optymalna waga modelu vs rynek = 0.08 live1x2 w=0.35 (n=726) liveOU w=0.25 (n=484) (wygładzone 50/50)
- `blend.ou`: 0.223 → **0.217** — optymalna waga O/U = 0.21
- `blend.ah`: 0.061 → **0.064** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.76 → **0.74** — backtest ligi B1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.058
- `league_weight.E1`: 0.57 → **0.58** — backtest ligi E1: optymalna waga modelu 0.00 (n=145, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.046
- `league_weight.E3`: 1.58 → **0.62** — backtest ligi E3: optymalna waga modelu 0.00 (n=124, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.049
- `league_weight.N1`: 1.61 → **2.0** — backtest ligi N1: optymalna waga modelu 0.50 (n=70, Δlog-loss +0.0025); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.158
- `league_weight.P1`: 1.52 → **1.34** — backtest ligi P1: optymalna waga modelu 0.20 (n=64, Δlog-loss +0.0005); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.106
- `league_weight.SP1`: 0.68 → **0.7** — backtest ligi SP1: optymalna waga modelu 0.00 (n=84, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.055
- `league_weight.SP2`: 0.65 → **0.67** — backtest ligi SP2: optymalna waga modelu 0.00 (n=100, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.053
- `league_weight.F1`: 0.74 → **0.76** — backtest ligi F1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.060
- `league_weight.F2`: 1.52 → **1.04** — backtest ligi F2: optymalna waga modelu 0.10 (n=55, Δlog-loss +0.0001); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.082
- `league_weight.I1`: 0.67 → **0.68** — backtest ligi I1: optymalna waga modelu 0.00 (n=92, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.054
- `league_weight.G1`: 0.76 → **0.78** — backtest ligi G1: optymalna waga modelu 0.00 (n=57, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.062
- `league_weight.D1`: 0.71 → **0.74** — backtest ligi D1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.058

## v18 — 2026-12-30 08:08 (nauka z historii)
- `blend.1x2`: 0.079 → **0.059** — optymalna waga modelu vs rynek = 0.04 live1x2 w=0.15 (n=849) liveOU w=0.25 (n=566) (wygładzone 50/50)
- `blend.ou`: 0.217 → **0.215** — optymalna waga O/U = 0.21
- `blend.ah`: 0.064 → **0.048** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.74 → **0.59** — backtest ligi B1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.035
- `league_weight.SC0`: 0.76 → **0.61** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.036
- `league_weight.E1`: 0.58 → **0.46** — backtest ligi E1: optymalna waga modelu 0.00 (n=145, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.027
- `league_weight.E2`: 0.61 → **0.48** — backtest ligi E2: optymalna waga modelu 0.00 (n=130, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.028
- `league_weight.E3`: 0.62 → **0.49** — backtest ligi E3: optymalna waga modelu 0.00 (n=124, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.029
- `league_weight.P1`: 1.34 → **1.58** — backtest ligi P1: optymalna waga modelu 0.20 (n=64, Δlog-loss +0.0005); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.093
- `league_weight.SP1`: 0.7 → **0.56** — backtest ligi SP1: optymalna waga modelu 0.00 (n=84, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.033
- `league_weight.SP2`: 0.67 → **0.53** — backtest ligi SP2: optymalna waga modelu 0.00 (n=100, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.031
- `league_weight.I2`: 0.62 → **0.5** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.029
- `league_weight.F1`: 0.76 → **0.61** — backtest ligi F1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.036
- `league_weight.F2`: 1.04 → **1.06** — backtest ligi F2: optymalna waga modelu 0.10 (n=55, Δlog-loss +0.0001); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.063
- `league_weight.I1`: 0.68 → **0.55** — backtest ligi I1: optymalna waga modelu 0.00 (n=92, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.032
- `league_weight.G1`: 0.78 → **0.62** — backtest ligi G1: optymalna waga modelu 0.00 (n=57, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.037
- `league_weight.D1`: 0.74 → **0.59** — backtest ligi D1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.035

## v19 — 2026-12-31 08:11 (nauka z historii)
- `blend.1x2`: 0.059 → **0.036** — optymalna waga modelu vs rynek = 0.01 live1x2 w=0.05 (n=891) liveOU w=0.25 (n=594) (wygładzone 50/50)
- `blend.ou`: 0.215 → **0.214** — optymalna waga O/U = 0.21
- `blend.ah`: 0.048 → **0.03** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.59 → **0.2** — backtest ligi B1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.007
- `league_weight.SC0`: 0.61 → **0.21** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.008
- `league_weight.E1`: 0.46 → **0.16** — backtest ligi E1: optymalna waga modelu 0.00 (n=145, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.006
- `league_weight.E2`: 0.48 → **0.17** — backtest ligi E2: optymalna waga modelu 0.00 (n=130, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.006
- `league_weight.E3`: 0.49 → **0.17** — backtest ligi E3: optymalna waga modelu 0.00 (n=124, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.006
- `league_weight.P1`: 1.58 → **1.18** — backtest ligi P1: optymalna waga modelu 0.20 (n=64, Δlog-loss +0.0005); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.042
- `league_weight.SP1`: 0.56 → **0.19** — backtest ligi SP1: optymalna waga modelu 0.00 (n=84, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.007
- `league_weight.SP2`: 0.53 → **0.18** — backtest ligi SP2: optymalna waga modelu 0.00 (n=100, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.006
- `league_weight.I2`: 0.5 → **0.17** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.006
- `league_weight.F1`: 0.61 → **0.21** — backtest ligi F1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.008
- `league_weight.F2`: 1.06 → **0.65** — backtest ligi F2: optymalna waga modelu 0.10 (n=55, Δlog-loss +0.0001); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
- `league_weight.I1`: 0.55 → **0.19** — backtest ligi I1: optymalna waga modelu 0.00 (n=92, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.007
- `league_weight.G1`: 0.62 → **0.21** — backtest ligi G1: optymalna waga modelu 0.00 (n=57, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.008
- `league_weight.D1`: 0.59 → **0.2** — backtest ligi D1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.007

## v20 — 2027-01-01 08:32 (nauka z historii)
- `blend.1x2`: 0.036 → **0.025** — optymalna waga modelu vs rynek = 0.01 live1x2 w=0.05 (n=891) liveOU w=0.25 (n=594) (wygładzone 50/50)
- `blend.ah`: 0.03 → **0.02** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.E1`: 0.16 → **0.15** — backtest ligi E1: optymalna waga modelu 0.00 (n=156, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.004
- `league_weight.E3`: 0.17 → **0.93** — backtest ligi E3: optymalna waga modelu 0.10 (n=124, Δlog-loss +0.0001); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
- `league_weight.P1`: 1.18 → **0.2** — backtest ligi P1: optymalna waga modelu 0.00 (n=68, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.005
- `league_weight.F2`: 0.65 → **0.43** — backtest ligi F2: optymalna waga modelu 0.05 (n=54, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.011

## v21 — 2027-01-02 07:59 (nauka z historii)
- `blend.1x2`: 0.025 → **0.035** — optymalna waga modelu vs rynek = 0.04 live1x2 w=0.15 (n=981) liveOU w=0.2 (n=654) (wygładzone 50/50)
- `blend.ou`: 0.214 → **0.207** — optymalna waga O/U = 0.20
- `blend.ah`: 0.02 → **0.028** — AH: 80% wagi 1x2 (brak historii AH)
- `league_weight.B1`: 0.2 → **0.65** — backtest ligi B1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
- `league_weight.SC0`: 0.21 → **0.67** — backtest ligi SC0: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
- `league_weight.E1`: 0.15 → **0.5** — backtest ligi E1: optymalna waga modelu 0.00 (n=156, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.018
- `league_weight.E2`: 0.17 → **0.53** — backtest ligi E2: optymalna waga modelu 0.00 (n=131, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.019
- `league_weight.E3`: 0.93 → **1.31** — backtest ligi E3: optymalna waga modelu 0.10 (n=124, Δlog-loss +0.0001); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.046
- `league_weight.P1`: 0.2 → **0.66** — backtest ligi P1: optymalna waga modelu 0.00 (n=68, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
- `league_weight.SP1`: 0.19 → **0.62** — backtest ligi SP1: optymalna waga modelu 0.00 (n=83, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.022
- `league_weight.SP2`: 0.18 → **0.59** — backtest ligi SP2: optymalna waga modelu 0.00 (n=99, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.021
- `league_weight.I2`: 0.17 → **0.55** — backtest ligi I2: optymalna waga modelu 0.00 (n=120, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.019
- `league_weight.F1`: 0.21 → **0.67** — backtest ligi F1: optymalna waga modelu 0.00 (n=63, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
- `league_weight.F2`: 0.43 → **0.91** — backtest ligi F2: optymalna waga modelu 0.05 (n=54, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.032
- `league_weight.I1`: 0.19 → **0.61** — backtest ligi I1: optymalna waga modelu 0.00 (n=90, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.021
- `league_weight.G1`: 0.21 → **0.69** — backtest ligi G1: optymalna waga modelu 0.00 (n=57, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.024
- `league_weight.D1`: 0.2 → **0.65** — backtest ligi D1: optymalna waga modelu 0.00 (n=72, Δlog-loss +0.0000); mnożnik wagi ogólnej, efektywnie 1X2 ≈ 0.023
