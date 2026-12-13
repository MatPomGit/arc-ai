# MSC-AAL-P09 — Granica prywatność–użyteczność przy agregacji czasowej zdarzeń Smart Home

**Program:** `arc-ai` · **obszar:** `privacy-utility-adl-coarsening` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_PROGRAM_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Granica prywatność–użyteczność przy agregacji czasowej zdarzeń Smart Home.

- **Proponowany wynik główny:** Ocena główna: różnica przewagi ataku wybranego na walidacji względem prioru, dla jednej wybranej na walidacji agregacji minus ślad surowy na tych samych domach testowych. Obie wersje muszą spełnić zamrożone ograniczenia recall i fałszywych alarmów; maksimum ataków na teście tylko opisowo. Brak ponownego wyboru na teście. Poziomy agregacji i model zagrożeń zamrozić przed testem; brak etykiet zdarzeń uniemożliwia rzeczywisty pomiar użyteczności.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P01`, `MSC-AAL-P03`.

## Warunkowe rozstrzygnięcie T01 (2026-12-13)

Ocena główna: różnica przewagi ataku wybranego na walidacji względem prioru, dla jednej wybranej na walidacji agregacji minus ślad surowy na tych samych domach testowych. Obie wersje muszą spełnić zamrożone ograniczenia recall i fałszywych alarmów; maksimum ataków na teście tylko opisowo. Brak ponownego wyboru na teście. Poziomy agregacji i model zagrożeń zamrozić przed testem; brak etykiet zdarzeń uniemożliwia rzeczywisty pomiar użyteczności. Szczegóły w main.tex i study.yaml. Nie aktywowano badania; protokół niezamrożony.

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
