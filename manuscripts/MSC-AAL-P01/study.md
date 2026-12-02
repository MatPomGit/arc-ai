# MSC-AAL-P01 — Prywatna i odporna na awarie architektura AAL z Google Home APIs, Matter i lokalnym AI

**Program:** `arc-ai` · **obszar:** `edge-ai-iot-architecture` · **rodzaj:** `IDEA` · **etap źródłowy:** `SOURCE_PLANNED_ARTICLE`.

## Projekt badania

**Przedmiot:** Prywatna i odporna na awarie architektura AAL z Google Home APIs, Matter i lokalnym AI.

- **Proponowany wynik główny:** odsetek kwalifikujących się zdarzeń bez poprawnego efektu logicznego do wspólnego terminu, włącznie ze zdarzeniami odrzuconymi. Estymand: ważona docelowymi prawdopodobieństwami warstw średnia sparowanych różnic local-first minus cloud-first.
- **Zakres i odrębność:** nowość samej odporności, trwałości i deduplikacji nie jest deklarowana. Kandydat na wkład: porównanie AAL przy wspólnym kontrakcie funkcjonalnym i ograniczeniach ujawniania danych. Odrębność pozostaje niepotwierdzona.
- **Metodologia:** syntetyczne sparowane scenariusze awarii, niezależny orakl, wspólne budżety zasobów, stratyfikowany bootstrap par i analiza cenzorowanego czasu odzyskania. Szczegóły i warunki aktywacji: [study.yaml](study.yaml) i [main.tex](main.tex). Protokół niezamrożony, brak wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Stanowisko badawcze

**`ST-06`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-carehome`** (`APP-ARC-09`): rola `PRIMARY`, decyzja `MVP`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
