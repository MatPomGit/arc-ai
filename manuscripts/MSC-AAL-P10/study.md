# MSC-AAL-P10 — Obserwowalność czynności ADL przy minimalnym zestawie czujników i ich awariach

**Program:** `arc-ai` · **obszar:** `adl-observability-sensor-placement` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_PROGRAM_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Obserwowalność czynności ADL przy minimalnym zestawie czujników i ich awariach.

- **Proponowany wynik główny:** Minimalna liczba sensorów spełniająca warunek dwóch sensorów rozróżniających każdą parę śladów różnych klas w skończonym deterministycznym modelu znanej pojedynczej erasure. Niewykonalność raportowana osobno; empiryczna czułość i fałszywe alarmy tylko w odrębnej kwalifikowanej walidacji.
- **Zakres i odrębność:** Dobór infrastruktury, nie klasyfikacja anomalii ani przypisanie osób.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P03`, `MSC-AAL-P05`, `MSC-AAL-P11`.

## Warunkowa wykonalność T01

Dla skończonych śladów deterministycznych bez awarii lub po znanej pojedynczej erasure wymagane są co najmniej dwa sensory odróżniające każdą parę śladów różnych klas. Minimalizacja jest wariantem multicover; nie stanowi sama w sobie nowości. Preferowane: wyczerpujący orakl małych instancji oraz algorytm zachłanny, bez modelu neuronowego. Dowód, przykład kontrolny i źródła w main.tex oraz ROADMAP.md. Ocena T01 (14.12.2026): rekomendacja warunkowego GO dla odrębnej pracy metodologicznej na skończonych instancjach, bez aktywacji badań. Walidacja zewnętrzna pozostaje warunkowa; metadane CASAS v1 (DOI 10.5281/zenodo.16343844) wskazują licencję CC BY 4.0, 49 gospodarstw i oryginalne identyfikatory sensorów, ale nie potwierdzają kwalifikacji śladów ani zgód. Nie pobierano danych. Twierdzenie H1 ma charakter analityczny, nie jest hipotezą statystyczną; H2 jest celem przyszłej ewaluacji. Wtórnie: koszt redundancji m2−m1 w sensorach tylko przy wykonalności r=2; osobno liczba i odsetek przypadków wykonalnych przy r=1, lecz niewykonalnych przy r=2 (mianownik: wykonalne r=1). Szczegółowe definicje i przypadki brzegowe w study.yaml. Protokół niezamrożony. Szczegóły oceny w ROADMAP.md i main.tex.

## Stanowisko badawcze

**`ST-06`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-carehome`** (`APP-ARC-09`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
