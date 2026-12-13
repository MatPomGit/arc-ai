# MSC-AAL-P03 — Nieinwazyjna detekcja anomalii ADL z czujników inteligentnego domu i lekkich modeli temporalnych

**Program:** `arc-ai` · **obszar:** `adl-temporal-anomaly-detection` · **rodzaj:** `IDEA` · **etap źródłowy:** `SOURCE_PLANNED_ARTICLE`.

## Projekt badania

**Przedmiot:** Nieinwazyjna detekcja anomalii ADL z czujników inteligentnego domu i lekkich modeli temporalnych.

- **Proponowany wynik główny:** Utrzymano warunkowe NO-GO dla pierwotnego protokołu, ponieważ nie potwierdzono etykiet anomalii na poziomie zdarzeń w rozłącznych domach. Jeżeli dane staną się kwalifikowane: HMM/Markov wobec reguł czasu i długości aktywności, dopasowanie alarmów 1:1, recall przy porównywalnym obciążeniu fałszywymi alarmami. Nie zastępować etykiet zdarzeń etykietami dnia.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Warunkowe rozstrzygnięcie T01 (2026-12-13)

Utrzymano warunkowe NO-GO dla pierwotnego protokołu, ponieważ nie potwierdzono etykiet anomalii na poziomie zdarzeń w rozłącznych domach. Jeżeli dane staną się kwalifikowane: HMM/Markov wobec reguł czasu i długości aktywności, dopasowanie alarmów 1:1, recall przy porównywalnym obciążeniu fałszywymi alarmami. Nie zastępować etykiet zdarzeń etykietami dnia. Szczegóły w main.tex i study.yaml. Nie aktywowano badania; protokół niezamrożony.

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
