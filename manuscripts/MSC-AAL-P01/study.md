# MSC-AAL-P01 — Prywatna i odporna na awarie architektura AAL z Google Home APIs, Matter i lokalnym AI

**Program:** `arc-ai` · **obszar:** `edge-ai-iot-architecture` · **rodzaj:** `IDEA` · **etap źródłowy:** `SOURCE_PLANNED_ARTICLE`.

## Projekt badania

**Przedmiot:** Prywatna i odporna na awarie architektura AAL z Google Home APIs, Matter i lokalnym AI.

- **Proponowany wynik główny:** odsetek kwalifikujących się wygenerowanych zdarzeń bez poprawnego efektu logicznego zatwierdzonego we wspólnym lokalnym rejestrze efektów do terminu t_i + tau_k (włącznie z granicą), z odrzuceniami w mianowniku. Proponowany termin jednej syntetycznej klasy: 1 s, nie kliniczny próg. Wynik wtórny: odsetek bez poprawnego efektu do wspólnego końca rekoncyliacji, 300 s po późniejszym z końca generacji i przywrócenia infrastruktury. Wszystkie terminy usług muszą mieścić się w tym horyzoncie. Estymand: ważona docelowymi prawdopodobieństwami warstw średnia sparowanych różnic local-first minus cloud-first.
- **Zakres i odrębność:** nowość samej odporności, trwałości i deduplikacji nie jest deklarowana. Zaakceptowany przez właściciela kierunek: wkład porównawczy AAL przy wspólnym kontrakcie funkcjonalnym i ograniczeniach ujawniania danych, bez deklaracji pierwszeństwa.
- **Metodologia:** syntetyczne sparowane scenariusze awarii, niezależny orakl, wspólne budżety zasobów, identyczna funkcja inferencji i dozwolone pola, trwałe bufory, retry i deduplikacja w obu ramionach, niezależny, niefiltrowany zapis wszystkich faktycznie zatwierdzonych efektów, także błędnych, nieznanych i powtórzonych; dopiero orakl ocenia poprawność. Cicha utrata oznacza brak efektu i trwałego, audytowalnego rozliczenia przyjęcia lub deklarację ukończenia bez efektu. Błędne, nieznane i powtórzone efekty, cicha utrata i niedozwolone ujawnienie naruszają kontrakt. Jawnie rozliczone zdarzenia oczekujące lub nieudane bez efektu pozostają stratami, lecz nie naruszają same przez się kontraktu rozliczalności. Niepełna obserwacja to awaria stanowiska testowego. T04 rekomenduje stały przedział Hoeffdinga jako główny oraz stratyfikowany bootstrap par jako analizę wrażliwości, bez wyboru metody po obejrzeniu wyników. Przy proporcjonalnej alokacji i półszerokości 0,03 potrzeba co najmniej 8198 niezależnych par (propozycja 8200); wagi, SESOI, wykonalność i liczebność pozostają do zatwierdzenia. [Kod planistyczny](analysis/precision.py) i [wyniki symulacji](analysis/precision.csv) nie są benchmarkiem architektur. Analiza cenzorowanego czasu odzyskania pozostaje bez zmian. Szczegóły i warunki aktywacji: [study.yaml](study.yaml) i [main.tex](main.tex). Protokół niezamrożony, brak wyników benchmarku.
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
