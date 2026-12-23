# MSC-AR-P20 — Kontrfaktyczna wartość interwencji XR przy kontrolowanej dostępności logów

**Program:** `arc-ai` · **obszar:** `counterfactual-adaptation` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Kontrfaktyczna wartość interwencji XR przy kontrolowanej dostępności logów.

- **Proponowany wynik główny:** Rozstrzygnięto rozbieżność study.md/main.tex: główny benchmark pełnych logów z kontrolowaną propensją, braki egzogeniczne tylko jako wrażliwość. MNAR wywołane interwencją należy do POLICY-P02. Wybrano DM, IPS i DR na prostym jednodecyzyjnym modelu, RMSE wartości polityki względem prawdy symulacyjnej; brak overlap oznacza brak identyfikacji.
- **Zakres i odrębność:** Działanie polityk XR przy kompletnych logach; AI-IDEA-01 bada odrębnie braki pomiaru wywołane interwencją.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-POLICY-P02`.

## Warunkowe rozstrzygnięcie T01 (2026-12-13)

Rozstrzygnięto rozbieżność study.md/main.tex: główny benchmark pełnych logów z kontrolowaną propensją, braki egzogeniczne tylko jako wrażliwość. MNAR wywołane interwencją należy do POLICY-P02. Wybrano DM, IPS i DR na prostym jednodecyzyjnym modelu, RMSE wartości polityki względem prawdy symulacyjnej; brak overlap oznacza brak identyfikacji. Szczegóły w main.tex i study.yaml. Nie aktywowano badania; protokół niezamrożony.

## Stanowisko badawcze

**`ST-03`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-xr`** (`APP-ARC-07`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-audio`**: status `SCOPE_CONSOLIDATED_PLAN`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-track`**: status `NEW_SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-unity`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`OptiCore`**: status `PRIVATE_REPOSITORY_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Źródłowe materiały rozwija publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); oryginalny identyfikator `XR-IDEA-14`.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## Uzupełnienie T01: kwalifikacja wkładu i danych (2026-12-14)

Przegląd celowany, nie systematyczny. Wang, Agarwal i Dudík (2017), [Optimal and Adaptive Off-policy Evaluation in Contextual Bandits](https://proceedings.mlr.press/v70/wang17a.html), ustalili ograniczenia MSE dla IPS/DR i zaproponowali SWITCH; Su et al. (2020), [Doubly robust off-policy evaluation with shrinkage](https://proceedings.mlr.press/v119/su20a.html), analizują kompromis obciążenie-wariancja. Nie przypisujemy P20 nowości estymatorów ani uniwersalnej przewagi DR. Saito et al. (2021), [Open Bandit Dataset and Pipeline](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html), już porównują OPE przy wielu politykach logujących w e-commerce. OBD nie jest zbiorem XR i nie stanowi prawdy kontrfaktycznej dla interwencji XR.

Gutiérrez-Rosales i Kaufman (2026), [FAIR-MR](https://doi.org/10.3390/mti10110122), opisują trzy strategie adaptacji geometrycznej i nie wykazują wyższej zagregowanej skuteczności online bandit. Sekcje 6.5 i 8 wskazują rzadkie pokrycie kontekst-akcja oraz obserwacyjny charakter porównań działań. To konkretna motywacja dla sprawdzenia błędu OPE w warunkach ograniczonej eksploracji, a nie dowód skuteczności P20. Artykuł deklaruje udostępnienie materiałów uzupełniających, lecz kwalifikacja ich licencji, schematu decyzji, pełnych prawdopodobieństw logowania, wszystkich kontekstów przed decyzją, prawdy odniesienia i dostępu do danych uczestników pozostaje NOT_VERIFIED. Nie pobierano danych osób. Rekonstrukcja Q nie zastępuje propensji ani wyniku alternatywnej akcji.

Wybór minimalnej ścieżki: wyłącznie samodzielna syntetyczna replikacja i analiza granic stosowalności DM/IPS/DR w kontekście decyzji geometrycznej XR (kontekst: trudność interakcji przed decyzją; akcja: brak adaptacji lub dopuszczalna modyfikacja celu; wynik: ograniczona miara odzyskania skuteczności po decyzji). To model abstrakcyjny, nie skalibrowany do osób. Prawda z niezależnej enumeracji rozkładu generującego, nie z dopasowanego estymatora DM. Wkład warunkowy: określenie obszaru stabilnej oceny przy kontrolowanej eksploracji i egzogenicznym ubytku całych rekordów MCAR; mechanizmy MAR/MNAR, adaptacyjne uczenie polityki i sekwencyjne efekty nie należą do minimalnego zakresu. Przy MCAR niezależnym od kontekstu, akcji i wyniku rozkład zachowanych rekordów pozostaje niezmieniony; oczekiwany efekt to głównie utrata precyzji, nie systematyczne obciążenie. Brak wsparcia nie jest naprawiany przez imputację lub clipping. Dla POLICY-P02 właściwy pozostaje odrębny problem granic identyfikacji przy MNAR. Odrębność PASS; wykonalność syntetyczna warunkowa, kwalifikacja realnych danych NOT_VERIFIED. Nie zatwierdzono aktywacji ani zamrożenia protokołu.

## Uzupełnienie analityczne T01 (2026-12-23)

W main.tex zdefiniowano kontrast polityk, trzy estymatory, warunek positivity i dokładny rozkład wariancji DR. Zaproponowano dwa konteksty, trzy dodatnie propensje, osobny przypadek braku wsparcia, pięciokrotny cross-fitting oraz trzy liczebności syntetycznych logów. Parametry robocze, bez zamrożenia. Wykonano dokładną enumerację ośmiu stanów w 18 wariantach parametrów jako diagnostykę algebraiczną T01, nie jako realizację zablokowanego T03–T06. Wyniki w results/t01_moments.csv; odtworzenie: python analysis/t01_exact_moments.py. Status DEFER bez zmiany.
