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
