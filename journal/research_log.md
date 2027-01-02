
## 2026-12-15 09:41 — research Claude (kod wyjścia 1)

Not logged in · Please run /login


## 2026-12-15 09:42 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.347 (Claude Code)_

Dzisiaj nie ma typów do sprawdzenia, więc nic nie zawetowałem i nie zmieniłem żadnego parametru. Zapisałem `state/research_2026-12-15.json` z pustą listą wet. W oknie były tylko 4 mecze League One/Two (Barnsley–MK Dons, Colchester–Port Vale, Doncaster–Oxford, Peterborough–Notts County). Dla tych lig waga modelu wynosi 0, więc najlepsze z odrzuconych typów mają EV około -16 do -18%, daleko poniżej progu 4%.

Nie dopisałem komentarza retrospektywnego. Sekcja `## 2026-12-15` jest już w `journal/komentarz.md`, zapisana w commicie c2ae1cb. Omawia ten sam jedyny rozliczony zakład (wygrana +0.63 SZ przy ujemnym CLV) i ten sam raport learn, więc drugi nagłówek z tą samą datą byłby duplikatem. Jeśli workflow wymaga nowego wpisu przy każdym uruchomieniu, mogę go dodać.

Nie stroję parametrów, bo nie ma do tego podstaw w danych. Walk-forward nie znalazł żadnego zakładu powyżej progów EV (n=0), a rynek jest lepiej skalibrowany niż model (log-loss 0.9791 wobec 0.9959). Pojedynczy zakład to za mało, żeby uznać problem za systematyczny.


## 2026-12-16 05:32 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.348 (Claude Code)_

**Podsumowanie:**

- Dziś była tylko jedna propozycja: X1, czyli wygrana AEK Athens na wyjeździe z Atromitosem po kursie 1.476. To typ eksploracyjny ze stawką 1 SZ i EV -14.7%. **Nie zawetowałem go**, bo nie znalazłem żadnej konkretnej informacji, która by go podważała.
- Mecz odbędzie się zgodnie z planem: to przełożona 7. kolejka Super League, 16.12 o 19:00 czasu greckiego (17:00 UTC), w Peristeri ([gentikoule.gr](https://www.gentikoule.gr/the_others/461959-oristike-gia-tis-16-dekembriou-to-atromitos-aek)).
- AEK zagra prawie w pełnym składzie. Koita wraca po pauzie za kartki, a Varga i Kairinen trenują normalnie. Brakuje tylko Zoubkova i Arriagi, którzy mają długie kontuzje ([onsports.gr](https://onsports.gr/podosfairo/superleague/story/881439/atromitos-aek-epistrefei-o-vasikos-koita-diathesimoi-vargka-kai-kairinen-gia-peristeri)). Według [iapopsi.gr](https://www.iapopsi.gr/sto-peristeri-i-aek-gia-epistrofi-stin-koryfi/) wygrana daje AEK powrót na pozycję lidera. W tym tygodniu AEK nie gra w pucharze, a następny mecz to Aris 20.12, więc rotacja raczej nie grozi.
- Na końcu `journal/komentarz.md` dopisałem sekcję `## 2026-12-16`. Wniosek: dotychczasowa wygrana to wariancja (CLV -1.8%). Rynek jest lepiej skalibrowany od modelu (log-loss 0.9791 vs 0.9959), a walk-forward nie znalazł żadnego zakładu powyżej progów EV.
- Nie zmieniłem żadnego parametru. Brak przewagi modelu to problem systematyczny, ale żadna zmiana w dozwolonych granicach go nie naprawi. Obniżenie `min_ev` przy EV około -15% dodałoby tylko zakłady ze stratą.

Plik researchu zapisałem jako `state/research_2026-12-16.json`.


## 2026-12-17 15:00 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.351 (Claude Code)_

Na dziś nie ma żadnych typów, więc nie zgłosiłem weta i nie robiłem researchu w sieci. Zapisałem `state/research_2026-12-17.json` i dopisałem na końcu `journal/komentarz.md` sekcję `## 2026-12-17`.

- **Brak typów:** w oknie był tylko jeden mecz, Crewe Alexandra – Salford City (League Two). Silnik ocenił 7 selekcji i odrzucił wszystkie, bo EV wynosiło od -16.7% do -20.4% przy progu 4%. Waga modelu dla tej ligi to 0, więc liczą się same kursy rynku, a po podatku każda selekcja jest na minusie.
- **Rozliczenie:** wczorajszy zakład Atromitos–AEK (0:3, wygrana AEK) dał +0.29 SZ. Bilans to 2 wygrane i 0 przegranych, saldo 100.92 SZ. Oba zakłady miały jednak ujemne EV przed meczem, a jedyne znane CLV też jest ujemne (-1.8%), więc to szczęście, nie przewaga.
- **Nauka modelu (v5):** rynek nadal przewiduje lepiej niż model (log-loss 0.9807 wobec 0.9966). Waga modelu w 1X2 spadła do 0.018. Jedynie w rynku powyżej/poniżej goli model coś dodaje (blend.ou 0.207 → 0.228).
- **Parametry:** niczego nie zmieniałem. Brak przewagi jest stały, ale obniżenie progu EV przy wartościach rzędu -17% dodałoby tylko przegrywające zakłady. Jak dotąd research nie zawetował żadnego typu, więc nie da się jeszcze ocenić, czy weta mają wartość.


## 2026-12-18 12:28 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.352 (Claude Code)_

Dzisiaj jest tylko jeden typ: zakład eksploracyjny X1, Nürnberg–Osnabrück (2. Bundesliga), poniżej 3.5 gola po kursie 1.556. **Nie wetuję go.** Termin się zgadza: piątek 18.12, godz. 18:30 czasu polskiego (17:30 UTC).

- **Nürnberg:** Fynn Otto (kontuzja łydki) raczej nie zagra. Kalogeropoulos wraca po pauzie za kartki, a Becker wraca do kadry po kontuzji kolana. To ostatni mecz przed przerwą zimową.
- **Osnabrück:** jest w dole tabeli i stracił Kyereha, który doznał urazu na ostatnim treningu. Był ich jedynym strzelcem od prawie dwóch miesięcy, więc ta informacja raczej wspiera typ „poniżej” niż go podważa.
- **Zastrzeżenie:** składy będą znane dopiero godzinę przed meczem, a źródła z tego samego dnia nie są całkiem zgodne co do Otto. Typ ma EV -14.9%, więc kupuje informację, a nie przewagę.

Research zapisałem w `state/research_2026-12-18.json`. Na koniec `journal/komentarz.md` dopisałem sekcję `## 2026-12-18`. Wynika z niej, że bilans 2W/0L to wariancja, a nie przewaga: rynek jest lepiej skalibrowany od modelu (log-loss 0.9807 wobec 0.9966). Symulacja na danych historycznych (walk-forward) nie znalazła ani jednego zakładu powyżej progów EV. Model coś dodaje tylko w rynku over/under. Nie zmieniałem żadnych parametrów, bo przy EV rzędu -15% żadna zmiana w dozwolonych granicach nie da przewagi.

Środowisko nie pozwoliło mi uruchomić walidacji JSON, więc nie sprawdziłem pliku researchu parserem. Napisałem go ręcznie w poprawnym formacie.

Źródła:
- [bundesliga.com – strona meczu](https://www.bundesliga.com/de/2bundesliga/spieltag/2026-2027/16/1-fc-nuernberg-vs-vfl-osnabrueck/lineup)
- [nordbayern.de – zapowiedź meczu](https://www.nordbayern.de/sport/1-fc-nuernberg/sprt-fcn-osnabruck-klose-ausrufezeichen-setzen-1.15398068)
- [clubfokus.de – kontuzja w Osnabrück](https://clubfokus.de/hiobsbotschaft-vor-fcn-spiel-einziger-osnabruecker-torschuetze-seit-fast-zwei-monaten-faellt-aus/)
- [t-online.de – liveticker](https://www.t-online.de/sport/live-ticker/fussball/2-bundesliga/sdc_fm-59726/nuernberg-osnabrueck-2-bundesliga-im-liveticker.html)


## 2026-12-19 06:41 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.353 (Claude Code)_

**Podsumowanie:** Dziś był tylko jeden typ i nie zawetowałem go: X1 (explore), Liverpool–Tottenham, Poniżej 3.5 gola @1.571, Anfield, sobota 19.12, 17:30 GMT. Termin jest potwierdzony, nic nie wskazuje na przełożenie.

- **Liverpool:** nie zagrają Gravenberch, Bradley, Ekitike, Leoni i Endo. Van Dijk (kolano) to poważna wątpliwość, opuścił już trzy ostatnie mecze.
- **Tottenham:** wracają Tonali i van Hecke. Brakuje Adarabioyo, Williams-Barnetta i Savio.
- **Forma:** Liverpool ostatnio zremisował 0:0 z Leeds, Spurs dwa razy 1:1. Zapowiedzi spodziewają się wyrównanego meczu z małą liczbą goli.

Żadna z tych informacji nie podważa Undera, a nieobecność Van Dijka model w dużej mierze już widział w ostatnich trzech meczach. Wyniki researchu ze źródłami zapisałem w `state/research_2026-12-19.json`. Jedno ze źródeł, zapowiedź Squawki, zablokowało pobranie strony (błąd 403), więc znam ją tylko ze skrótu w wynikach wyszukiwania.

Na końcu `journal/komentarz.md` dopisałem sekcję `## 2026-12-19`. Bilans to 2W/1L (saldo 99.92 SZ), ale wszystkie trzy zakłady miały ujemne EV przed meczem, więc wyniki to wariancja. Prawdziwy problem jest systematyczny: rynek jest lepiej skalibrowany od modelu, a walk-forward nie znajduje żadnego zakładu powyżej progów EV (n=0). Parametrów w `config.json` nie zmieniałem, bo żadna zmiana w dozwolonych granicach nie da przewagi przy EV rzędu -5…-15%.


## 2026-12-20 06:36 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.353 (Claude Code)_

Dziś nie ma weta: jedyny typ, X1 (Santa Clara – Vitória Guimarães, Poniżej 2.5 @1.69, explore), przechodzi bez zmian. Zapisałem `state/research_2026-12-20.json` i dopisałem sekcję `## 2026-12-20` na końcu `journal/komentarz.md`. Nie zmieniałem żadnych parametrów.

- **Termin i składy:** mecz odbędzie się zgodnie z planem, dziś o 20:30 UTC na Estádio de São Miguel. Zapowiedzi nie podają kontuzji ani zawieszeń, a przewidywane składy są podstawowe.
- **Co przemawia za Under:** Vitória nie wygrała żadnego z 6 meczów wyjazdowych i w 4 z nich nie strzeliła gola. Santa Clara ma 4 czyste konta w ostatnich 10 meczach. W bezpośrednich meczach pada średnio 2.1 gola.
- **Niepewność, której model nie zna:** Vitória ma nowego trenera, Álvaro Pacheco. Nie wskazuje to jednak, czy goli będzie więcej, czy mniej, więc nie było podstaw do weta.
- **Retrospektywa:** bilans to 3W/1L, ale wszystkie cztery zakłady miały ujemne EV przed meczem, więc to wariancja, a nie przewaga. W ledgerze są tylko dwa CLV (-1.8% i +0.5%), a dla B0003 i B0004 ich brakuje. Do tej pory research nie zawetował żadnego typu, więc jego wartości nie da się jeszcze ocenić.
- **Do sprawdzenia:** dzisiejsza nauka (wersja 8 algorytmu) podniosła wagi modelu w wielu ligach, np. SP1 z 0 do 0.68 i I1 z 0 do 0.67, mimo że backtest w tych ligach daje optymalną wagę 0.00 i zerową poprawę log-loss. Wygląda to na błąd reguły aktualizacji, a nie na sygnał z danych. Zanotowałem to w komentarzu.

Źródła:
- [SAPO – zapowiedź i przewidywane składy](https://sapo.pt/artigo/santa-clara-x-vitoria-sc-antevisao-ausencias-e-onzes-provaveis-6b2713a01959d570a6588992)
- [O Minho – Petit przed meczem](https://ominho.pt/petit-quer-resposta-imediata-do-santa-clara-frente-ao-vitoria/)
- [Gainblers – statystyki](https://gainblers.com/us/bets/football/portugal/primeira-liga/santaclara-vitoriaguimaraes/)
- [O Jogo – Álvaro Pacheco](https://www.ojogo.pt/futebol/artigo/alvaro-pacheco-temos-de-jogar-com-alma-ambicao-confianca-e-felizes-porque-estamos-a-jogar-pelo-vitoria/18160472)
- [ESPN – mecz 401885359](https://www.espn.com/soccer/match/_/gameId/401885359)


## 2026-12-21 07:11 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.353 (Claude Code)_

Dziś był tylko jeden typ i nie zawetowałem go: X1, Chelsea–Aston Villa (Premier League, 21.12 o 20:00 GMT), Powyżej 3.5 gola @2.25. To zakład eksploracyjny z EV -11.5%.

- **Termin:** podglądy z 20–21 grudnia potwierdzają mecz w poniedziałek na Stamford Bridge. Nie ma informacji o przełożeniu ani odwołaniu.
- **Kadry:** Chelsea zagra bez Emeghi (uraz ścięgna), Caicedo jest gotowy do gry. Villa nie ma Lindelöfa i Goretzki (według części źródeł także Onany). Chelsea miała tydzień przerwy, więc rotacja jest mało prawdopodobna.
- **Gole:** dane raczej wspierają Over. Mecze Chelsea dały najwięcej goli w lidze (57), a Villa strzeliła najwięcej goli na wyjazdach (16). Ostatnie wyniki to 3:2 Chelsea z Manchesterem City i 6:0 Villi z Coventry, a kilku typerów przewiduje 2:2.
- **Uwaga do źródeł:** przewidywane składy są w różnych serwisach niespójne, np. ci sami zawodnicy przypisywani są do różnych klubów. Traktuję je ostrożnie, ale nie dają powodu do weta.

W komentarzu retrospektywnym zapisałem, że bilans 4W/1L to wariancja, a nie przewaga: wszystkie pięć zakładów miało ujemne EV, a CLV jest znane tylko dla dwóch z nich. Model nadal przegrywa z rynkiem w kalibracji (log-loss 0.9966 wobec 0.9807 rynku), a test na danych historycznych nie znalazł ani jednego zakładu powyżej progów EV. Wagi lig podniesione wczoraj bez podstaw w danych dziś częściowo spadły (np. SP1 z 0.68 na 0.55), ale nadal są daleko od zera, więc regułę ich aktualizacji trzeba sprawdzić w kodzie. Parametrów nie zmieniałem, bo żadna dozwolona zmiana nie da przewagi przy EV -11.5%.

Pliki:
- `state/research_2026-12-21.json` (zapisany, bez wet)
- `journal/komentarz.md` (dopisana sekcja `## 2026-12-21`)

Źródła:
- [The Analyst – Chelsea vs Aston Villa Prediction](https://theanalyst.com/articles/chelsea-vs-aston-villa-prediction-premier-league-preview-12-2026)
- [Khel Now – preview](https://khelnow.com/football/chelsea-vs-aston-villa-preview-premier-league-202612)
- [The Football Faithful – prediction 21.12](https://thefootballfaithful.com/chelsea-vs-aston-villa-prediction-odds-21-12-2026/)
- [The Hard Tackle – preview](https://thehardtackle.com/round-up/2026/12/21/chelsea-vs-aston-villa-preview-prediction-probable-lineups-tactics-team-news-key-stats-2/)
- [7M Sport – preview](https://news.7msport.com/news/newsdata/20261220/278200.shtml)
- [Football Whispers – prediction](https://footballwhispers.com/blog/chelsea-vs-aston-villa-prediction-21-12-2026/)


## 2026-12-22 08:00 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.355 (Claude Code)_

Dziś nie ma typów, więc nie było czego wetować ani sprawdzać w sieci. Silnik ocenił 21 selekcji z trzech meczów: Braga–Académico de Viseu, Sporting–Estoril (obie z ligi portugalskiej) i Mansfield–Leyton Orient (League One). Wszystkie miały EV od -14% do -19% przy progu +4%, czyli żadna nie dawała przewagi po podatku.

Zapisałem `state/research_2026-12-22.json` z pustą listą wet i krótkim wyjaśnieniem, skąd brak typów.

Na końcu `journal/komentarz.md` dopisałem sekcję z dzisiejszą datą:
- **Wczorajszy zakład:** B0006 (Chelsea–Aston Villa 0:2, Powyżej 3.5) przegrał, ale to mieści się w wariancji.
- **CLV:** znamy je dla trzech zakładów (-1.8%, +0.5%, -0.7%), średnio jest lekko na minusie. Dla pozostałych trzech jeszcze nie ma kursów zamknięcia z football-data.
- **Model:** rynek wciąż prognozuje lepiej niż model, a test historyczny nie znalazł ani jednego zakładu z dodatnim EV. Brak przewagi jest stały i wynika z procesu, a nie z pecha.
- **Korekta:** w komentarzach z 20–21.12 błędnie nazwałem wagi lig (`league_weight`) artefaktem. To mnożnik ogólnej wagi modelu, więc te wartości są zamierzone.
- **Weta:** research nadal nie zawetował żadnego typu, więc nie da się ocenić, czy weta mają wartość.

Nie zmieniałem żadnego parametru, bo przy EV rzędu -15% żadne dozwolone ustawienie nie stworzy przewagi.


## 2026-12-23 07:29 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.357 (Claude Code)_

Dziś nie ma żadnych typów, więc nie było czego badać ani wetować. Jedynym meczem w oknie jest Olympiacos–AEK Ateny (liga grecka, 23.12, 18:00 UTC). Najlepsza z 7 selekcji, Poniżej 2.5 @1.833, ma EV -15.6%, a reszta od -16.4% do -21.4%. Wszystkie są daleko poniżej progu 4%. Plik `state/research_2026-12-23.json` zawiera puste weta i krótkie uzasadnienie.

Od wczoraj nie rozliczono nowych zakładów: bilans nadal 4W/2L, saldo 99.77 SZ. Wszystkie sześć zakładów miało ujemne EV przed meczem, więc wynik to wariancja, a nie przewaga. Znane CLV są średnio lekko ujemne. Brakujące CLV dla B0003, B0004 i B0006 to opóźnienie football-data.co.uk, a nie błąd.

Nauka v11 pokazuje to samo co wcześniej: rynek przewiduje lepiej niż model, a test na historii nie znalazł ani jednego zakładu powyżej progów EV 0–12%. Brak przewagi jest więc systematyczny. Wyraźniejszy sygnał model daje tylko w lidze angielskiej (E0) i tureckiej (T1).

Dopisałem sekcję `## 2026-12-23` na końcu `journal/komentarz.md`, bez zmian we wcześniejszych wpisach. Nie zmieniłem żadnego parametru, bo żadna wartość w dozwolonych granicach nie da przewagi przy EV rzędu -15%.


## 2026-12-24 07:40 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś nie było żadnych typów, więc nikt nic nie wetował. W oknie silnika nie było ani jednego meczu: liczba meczów 0, lista bliskich typów pusta. To Wigilia i przerwa świąteczna, więc nie było czego sprawdzać w sieci.

- **Plik researchu:** zapisałem `state/research_2026-12-24.json` z pustą listą wet i notatką o braku meczów.
- **Komentarz:** dopisałem na końcu `journal/komentarz.md` sekcję `## 2026-12-24`, wcześniejszych wpisów nie zmieniałem. Od wczoraj nie rozliczono żadnych zakładów: bilans 4W/2L, saldo 99.77 SZ. Znane CLV jest średnio lekko ujemne, a dla B0003, B0004 i B0006 dalej go brakuje, bo kursy zamknięcia dochodzą z opóźnieniem.
- **Wnioski z nauki modelu (wersja 12):** rynek nadal jest lepiej skalibrowany od modelu. Test na historii nie znalazł żadnego zakładu powyżej progów EV, więc brak przewagi wynika z procesu, a nie z pecha. Model coś dodaje tylko w lidze angielskiej (E0) i tureckiej (T1).
- **Parametry:** niczego nie stroiłem, bo nie ma nowych danych, a żadna zmiana w dozwolonych granicach nie da przewagi.


## 2026-12-25 07:54 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś nie było żadnych propozycji do zbadania, więc nie ma też żadnego weta. Silnik nie znalazł na 25.12 ani jednego meczu, bo to Boże Narodzenie. Zapisałem plik `state/research_2026-12-25.json` z pustą listą wet i notatką o przerwie świątecznej. Ligi wracają 26.12 (Boxing Day w Anglii).

Na końcu `journal/komentarz.md` dopisałem sekcję `## 2026-12-25`; wcześniejszych wpisów nie zmieniałem:
- **Wyniki:** od wczoraj nic nie rozliczono. Bilans to nadal 4W/2L, saldo 99.77 SZ (ROI -3.8%). Wszystkie sześć zakładów miało ujemne EV przed meczem, więc wynik to wariancja, a nie dowód przewagi.
- **CLV:** znane wartości są średnio lekko ujemne (-1.8%, +0.5%, -0.7%). Brak CLV dla trzech zakładów to opóźnienie football-data, wydłużone przez święta.
- **Model:** rynek nadal jest lepiej skalibrowany od modelu (log-loss 0.9799 vs 0.9930), a symulacja na danych historycznych nie znajduje żadnego zakładu powyżej progów EV (n=0). Brak przewagi jest więc systematyczny, a nie wynikiem pecha.
- **Wagi lig:** model coś dodaje tylko w ligach T1, E0 i D2. Zaznaczyłem, że mnożnik wagi modelu w League Two (`league_weight.E3`) skoczył z 1.37 do górnej granicy 2.0, choć opiera się na bardzo małej poprawie (Δlog-loss +0.0006 przy n=124). Warto obserwować typy z tej ligi.

Parametrów nie zmieniałem, bo bez nowych danych nie było do tego podstaw.


## 2026-12-26 07:34 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Nie zawetowałem dzisiejszego jedynego typu. To X1 (explore): Chesterfield–Northampton, Poniżej 2.5 gola po kursie 2.05, EV -8.2%. Zapisałem plik `state/research_2026-12-26.json` z pustą listą wet i dopisałem komentarz `## 2026-12-26` na końcu `journal/komentarz.md`.

- **Termin:** mecz jest zaplanowany na dziś, 15:00, na Proact Stadium. Nie znalazłem żadnej informacji o przełożeniu ani inspekcji boiska.
- **Forma:** Chesterfield jest 3. w tabeli, ma 34 pkt i rzadko przegrywa u siebie. Northampton jest 20. i słabo strzela na wyjazdach. Zapowiedź Squawki typuje 1-0, co raczej wspiera Under.
- **Słabe punkty researchu:** nie znalazłem potwierdzonych informacji o kontuzjach ani zawieszeniach w żadnej z drużyn. Strona Squawki zwróciła błąd 403, więc te dane pochodzą tylko z opisu w wynikach wyszukiwania, a nie z pełnego artykułu.
- **Na co uważać:** typ pochodzi z League Two (E3), gdzie mnożnik wagi ligi wczoraj skoczył do górnej granicy 2.0, choć poprawa log-loss była minimalna. Dlatego dużą różnicę między modelem (0.60) a rynkiem (0.45) trzeba czytać ostrożnie. Ten zakład będzie dobrym testem CLV dla tej ligi.
- **Strojenie:** nie zmieniłem żadnego parametru, bo jeden typ to za mało, by mówić o problemie systematycznym. Rynek nadal jest lepiej skalibrowany od modelu (log-loss 0.9799 vs 0.9930), a walk-forward wciąż nie znajduje żadnego zakładu powyżej progów EV.

Źródła:
- [Squawka – zapowiedź Chesterfield vs Northampton, 26.12.2026](https://www.squawka.com/en/news/previews/chesterfield-vs-northampton-predictions-saturday-26-12-2026/)
- [The Stats Zone – zapowiedź](https://www.thestatszone.com/chesterfield-vs-northampton-preview-team-news-prediction-254329)


## 2026-12-27 07:25 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś nie zawetowałem żadnego typu. Jedyna propozycja, explore X1 (Coventry–Chelsea, Powyżej 2.5 @1.714, EV -10.6%), przechodzi dalej. Mecz odbędzie się zgodnie z planem 27.12 o 14:00 UTC. Chelsea zagra bez zawieszonego Colwilla, a osłabiona obrona raczej sprzyja typowi na Over. Coventry nie ma Awoniyiego i Ecclesa (obaj z kontuzją kostki). Zapowiedzi obstawiają wygraną Chelsea, przy której gole strzelają obie drużyny (1-2 albo 1-3), co pasuje do typu.

Zapisałem `state/research_2026-12-27.json` i dopisałem na końcu `journal/komentarz.md` sekcję `## 2026-12-27`. Porażka B0007 w E3 mieści się w wariancji. Model nadal nie ma przewagi: rynek trafniej szacuje prawdopodobieństwa (log-loss 0.9799 wobec 0.9930 modelu), a test historyczny nie znalazł żadnego zakładu powyżej progów EV (n=0). Nie stroiłem parametrów, bo learn v15 sam już obniżył wagę E3 z 2.0 do 1.42.

Źródła:
- [Football365](https://www.football365.com/match-preview/coventry-vs-chelsea-prediction-returning-stars-to-give-visitors-all-three-points)
- [Squawka](https://www.squawka.com/en/news/previews/coventry-vs-chelsea-predictions-sunday-27-12-2026/)
- [Britbrief](https://britbrief.co.uk/sports/football/chelsea-xi-vs-coventry-lacroix-and-joao-pedro-set-to-start.html)
- [Onside Arena](https://onsidearena.com/match/coventry-city-vs-chelsea-gw17-162)


## 2026-12-28 08:20 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś nie ma weta: jedyny typ, X1 (Gil Vicente–Arouca, Poniżej 2.5 @1.69, explore), przechodzi bez zmian. ESPN potwierdza termin: 28.12 o 18:45 UTC w Barcelos, bez informacji o przełożeniu. To mecz środka tabeli: Gil Vicente jest 5., Arouca 7. Arouca nie wygrała w 5 ostatnich meczach, w tym trzy remisy (1:1, 1:1, 0:0). Nie znalazłem aktualnych informacji o kontuzjach, zawieszeniach ani składach na ten mecz — wyszukiwania zwracały tylko poprzednie sezony — więc nie ma konkretnej podstawy do weta.

Wynik researchu zapisałem w `state/research_2026-12-28.json`. Na końcu `journal/komentarz.md` dopisałem sekcję `## 2026-12-28`. Wygrana B0008 (+0.50 SZ) to wariancja: wszystkie 8 zakładów miało ujemne EV przed meczem. CLV znamy wciąż tylko dla trzech zakładów i jest średnio lekko ujemne; dla pozostałych pięciu brakuje go przez opóźnienie football-data. Walk-forward nadal nie znajduje żadnego zakładu powyżej progów EV (n=0), więc brak przewagi jest systematyczny. Parametrów nie stroiłem, bo nie widać nowego systematycznego problemu.

Źródła:
- [ESPN – Gil Vicente v Arouca](https://www.espn.com/soccer/match/_/gameId/401885355)
- [ESPN – Arouca v Gil Vicente, 28.12.2025](https://global.espn.com/football/match/_/gameId/750381/gil-vicente-arouca)
- [FotMob – Gil Vicente vs Arouca](https://www.fotmob.com/ar/matches/gil-vicente-vs-arouca/6gyvnwh)


## 2026-12-29 08:38 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś nie zawetowałem żadnego typu, a plik `state/research_2026-12-29.json` ma pustą listę `vetoes`. Jedyny typ to zakład eksploracyjny X1: Tottenham–Brighton, Poniżej 2.5 gola @2.05. Według Sports Mole mecz odbędzie się zgodnie z planem, dziś o 19:30 GMT. Kontuzje są znane od dawna i rynek je już wycenia. Po stronie Spurs wypadają m.in. Simons, Odobert, Savio, Mudryk i Dubravka, a Marmoush jest niepewny. W Brighton nie zagrają Dunk, Mitoma i Ferguson.

Dane działają w obie strony. Za Underem przemawia to, że Spurs strzelili tylko 18 goli w 17 meczach, a Brighton straciło najmniej w lidze (11) i ma 4 czyste konta w ostatnich 5 meczach. Przeciw niemu: Brighton strzeliło najwięcej goli w lidze (36), dwa ostatnie mecze wygrało po 4:0, a Sports Mole typuje 1:3. Nie znalazłem konkretnej informacji, której model nie zna, więc nie było podstaw do weta.

W `journal/komentarz.md` dopisałem sekcję `## 2026-12-29`. Główny wniosek: znanych jest już sześć wartości CLV i średnio wynoszą ok. -2,5%, a najsłabsze są przy Underach z E3 i P1. Bilans 6W/3L to więc wariancja, a nie przewaga. Learn v17 nadal pokazuje, że rynek jest lepiej skalibrowany od modelu (log-loss 0.9872 vs 0.9998). Parametrów nie zmieniałem, bo v17 sam ściągnął wagę ligi E3 z 1.58 do 0.62.

Źródła:
- [Sports Mole – zapowiedź Tottenham vs Brighton](https://www.sportsmole.co.uk/football/spurs/preview/spurs-vs-brighton-prediction-team-news-lineups_611902.html)
- [Dave.sport – kontuzje przed meczem Tottenham vs Brighton](https://dave.sport/news/tottenham-vs-brighton-injury-news-29-dec-2026/)


## 2026-12-30 08:10 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś nie ma weta. Jedyny typ to X1 Ipswich–Chelsea (Premier League, 30.12 o 20:15 UTC, Powyżej 2.5 gola @1.769, explore) i zostaje bez zmian. Termin meczu jest potwierdzony.

- **Argumenty przeciw Overowi:** Chelsea nie ma Emeghi, a jej najskuteczniejszy napastnik João Pedro (8 goli w 8 meczach) ma uraz kolana i jego występ stoi pod dużym znakiem zapytania. Do tego Ipswich nie strzelił gola w 4 z ostatnich 5 meczów.
- **Dlaczego bez weta:** Pedro jest tylko niepewny, nie wykluczony, a wiadomość o urazie krąży od 28.12, więc rynek już ją uwzględnia. To prawdopodobnie wyjaśnia część różnicy między modelem (0.63) a rynkiem (0.54). Po stronie Overa przemawia to, że Chelsea traci dużo goli: jedno czyste konto w 8 meczach.
- **Komentarz retrospektywny:** Bilans 7W/3L to wariancja, bo wszystkie zakłady miały ujemne EV przed meczem. Średnie CLV ze znanych sześciu zakładów wynosi ok. -2,5%, więc proces nie bije kursu zamknięcia. Learn v18 obniżył `blend.1x2` do 0.059, co jest zgodne z danymi. Weta wciąż nie było, więc ich wartości nie da się ocenić.
- **Parametry:** niczego nie stroiłem. Nie widać systematycznego problemu, którego learn by sam nie korygował.

Zapisałem `state/research_2026-12-30.json` i dopisałem sekcję `## 2026-12-30` na końcu `journal/komentarz.md`.

Źródła:
- [Sports Mole – zapowiedź Ipswich vs Chelsea](https://sportsmole.co.uk/football/ipswich-town/relegation-battle/preview/ipswich-vs-chelsea-prediction-team-news-lineups_611973.html)
- [LiveScore – uraz kolana João Pedro](https://www.livescore.com/en/news/football/premier-league/joao-pedro-knee-doubt-clouds-coventry-hat-trick-as-chelsea-head-to-ipswich-short-of-strikers-chelsea-news/)
- [Sports Mole – lista kontuzji Chelsea](https://www.sportsmole.co.uk/football/chelsea/injury-news/injuries-and-suspensions/joao-pedro-knee-scare-chelsea-injury-suspension-list-vs-ipswich_611928.html)


## 2026-12-31 08:11 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś nie było żadnego typu do sprawdzenia, więc nie ma też wet. W oknie nie było meczów (Sylwester): `fixtures` 0, lista propozycji (`picks`) pusta, brak typów blisko progu (`near_misses`), dlatego nie robiłem researchu w sieci. Zapisałem `state/research_2026-12-31.json` z pustą listą wet i krótką notatką, skąd brak typów.

- **Wynik:** B0011 (Ipswich–Chelsea 0:4, Powyżej 2.5) wygrał +0.54 SZ. Bilans to 8W/3L, saldo 101.08 SZ (ROI +9.8%). Wszystkie 11 zakładów miało jednak ujemne EV przed meczem, więc plus na koncie to wariancja, a nie przewaga.
- **CLV:** sześć znanych wartości daje średnio ok. -2.5%, czyli proces nie bije kursu zamknięcia. Dla B0003, B0004, B0006, B0010 i B0011 CLV jeszcze nie ma, co wynika z opóźnienia football-data.
- **Model:** po nauce z historii (v19) rynek nadal jest lepiej skalibrowany od modelu. Udział modelu w 1X2 (`blend.1x2`) spadł do 0.036. Model daje realny sygnał tylko w O/U oraz w ligach E0 i T1.

Dopisałem na końcu `journal/komentarz.md` sekcję `## 2026-12-31`. Parametrów nie zmieniałem, bo nie widać systematycznego problemu, a learn sam koryguje wagi.


## 2027-01-01 08:34 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś jest tylko jeden typ i nie zawetowałem go. To zakład eksploracyjny X1: York City–Salford City (League Two, 1.01, godz. 15:00), Poniżej 3.5 gola @1.556. Wynik researchu zapisałem w `state/research_2027-01-01.json`.

- **Termin meczu:** potwierdzony w dwóch zapowiedziach ([TheStatsZone](https://www.thestatszone.com/york-city-vs-salford-preview-team-news-prediction-257884), [Sportsgambler](https://www.sportsgambler.com/betting-tips/football/york-city-vs-salford-prediction-lineups-odds-2027-01-01/)).
- **Składy:** York nie zagra bez Williamsa i Fallowfielda, Salford bez Rose'a i Bondsa, a Scarr jest niepewny. Najlepsi strzelcy obu drużyn (Pearce i Langstaff) są dostępni, więc braki nie dotyczą kluczowych graczy.
- **Dlaczego bez weta:** York ma Over 2.5 w 8 z ostatnich 10 meczów, ale to dane z wyników, które model już zna. Nie znalazłem konkretnej informacji spoza modelu, która podważałaby typ. Jedyne ryzyko dla Undera to trzeci mecz w 6 dni, co może oznaczać rotację i zmęczenie.

W `journal/komentarz.md` dopisałem sekcję `## 2027-01-01`:
- **CLV:** doszły dwie nowe wartości: B0010 -2.2% i B0011 -6.2%. Osiem znanych daje średnio ok. -2.9%, więc proces systematycznie nie bije kursu zamknięcia. Dodatni bilans 8W/3L to wariancja.
- **Wartość researchu:** przy B0011 wczorajsza uwaga o niepewnym występie João Pedro zgadzała się z kierunkiem ruchu kursu. To pierwszy, słaby sygnał, że research wyłapuje informacje, które rynek później wycenia.
- **Waga ligi E3:** `league_weight.E3` mocno się waha (2.0 → 1.42 → 0.62 → 0.17, dziś 0.93) przy prawie zerowej poprawie log-loss. Wygląda to na szum reguły aktualizacji, a dzisiejszy typ pochodzi właśnie z E3.

Nie zmieniłem żadnego parametru. Ręczną zmianę wagi E3 nadpisałby następny przebieg `learn`.


## 2027-01-02 08:00 — research Claude (kod wyjścia 0)

_Uwierzytelnianie: sekret CLAUDE_CODE_OAUTH_TOKEN, długość 108; claude 2.1.358 (Claude Code)_

Dziś jest tylko jeden typ i nie wetowałem go: X1 Brentford–Crystal Palace (Powyżej 2.5 @1.645, explore). Plik researchu zapisałem jako `state/research_2027-01-02.json`, a komentarz z 2027-01-02 dopisałem na końcu `journal/komentarz.md`.

- **Termin:** mecz potwierdzony na 2.01.2027, 15:00 GMT, na Gtech Community Stadium.
- **Kadry:** w Brentford brakuje tylko Hickeya. Palace nie ma Mateta, Sarra, Chilwella i Riada, a Kamada pauzuje za kartki.
- **Dlaczego bez weta:** braki w ataku Palace są jedynym argumentem przeciw Overowi. Rynek je jednak zna, bo kurs 1.64 w źródłach zgadza się z naszym. Reszta raczej wspiera typ: Palace jest 19. i traci 41 goli w 18 meczach, a w 3 z 4 ostatnich meczów H2H padło powyżej 2.5 gola.
- **Komentarz:** bilans 9W/3L przy ujemnym EV wszystkich zakładów to wariancja. Średnie CLV z ośmiu znanych zakładów wynosi ok. -2.9%, więc proces nie bije kursu zamknięcia.
- **Wagi lig:** mnożniki lig z optymalną wagą modelu 0 wahają się między kolejnymi wersjami (ok. 0.6 → 0.2 → 0.6), choć backtest się nie zmienia. Efektywne wagi to tylko 0.02–0.05, więc wpływ na typy jest mały. Nie stroiłem parametrów, bo learn nadpisałby ręczną zmianę.

Źródła:
- [Toffeeweb](https://www.toffeeweb.com/brentford-v-crystal-palace-betting-tips-premier-league-02-01-2027/)
- [The Hard Tackle](https://thehardtackle.com/round-up/2027/01/02/brentford-vs-crystal-palace-preview-prediction-probable-lineups-tactics-team-news-key-stats/)
- [Squawka](https://www.squawka.com/en/news/previews/brentford-vs-crystal-palace-predictions-today-02-01-2027/)
- [WhoScored](https://www.whoscored.com/matches/1983696/preview/england-premier-league-2026-2027-brentford-crystal-palace)
- [Ladbrokes](https://www.ladbrokes.com/en/news/brentford-crystal-palace-premier-league-predictions-2027-01-02/)

