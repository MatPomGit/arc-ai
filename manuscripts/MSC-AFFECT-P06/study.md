# MSC-AFFECT-P06 — Zamkniętopętlowy kontroler adaptacyjnej gry z bramkowaniem niepewności

**Program:** `arc-ai` · **obszar:** `adaptive-control` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PLANNED`.

## Projekt badania

**Przedmiot:** Zamkniętopętlowy kontroler adaptacyjnej gry z bramkowaniem niepewności.

- **Proponowany wynik główny:** Wybrano ograniczony regulator krokowy z martwą strefą i wstrzymaniem aktualizacji przy niepewności. Najpierw wyłącznie symulacja: główny wynik to średnie bezwzględne odchylenie okienkowej skuteczności od ustalonego celu, porównanie z identycznym regulatorem bez bramki. Historyczny projekt N-of-1 pozostaje nieaktywowaną alternatywą; nowe badanie ludzi wymaga odrębnego projektu z liczebnością zaokrągloną do wielokrotności 20.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu wkładu naukowego i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Decyzja metodologiczna (2026-12-13)

Wybrano ograniczony regulator krokowy z martwą strefą i wstrzymaniem aktualizacji przy niepewności. Najpierw wyłącznie symulacja: główny wynik to średnie bezwzględne odchylenie okienkowej skuteczności od ustalonego celu, porównanie z identycznym regulatorem bez bramki. Historyczny projekt N-of-1 pozostaje nieaktywowaną alternatywą; nowe badanie ludzi wymaga odrębnego projektu z liczebnością zaokrągloną do wielokrotności 20. Protokół niezamrożony, brak wyników.

## Stanowisko badawcze

**`ST-03`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-2d-desktop`** (`APP-ARC-01D`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-regulation-mobile`** (`APP-ARC-02`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`, `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-eye`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Kanoniczny projekt prowadzi ARC AI. [Zachowany plan źródłowy P06](source_plan.md) stanowi zapis dawnego programu ARC Affective; odnośniki w tym pliku mają charakter historyczny. [Archiwum dokumentacji](../../archive/arc-affective/README.md) zawiera mapę migracji.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## Uzupełnienie modelu (2026-12-23)
Model Bernoulliego z exogenous ability, zakłóconym wynikiem okna i osobną flagą jakości. Regulator identyczny poza bramką; niezależne wyniki referencyjne, wspólne losowania egzogeniczne i niezależne ziarna scenariuszy. Warianty stacjonarne, uczenia, skoku, błędów sygnału i jakości. Wstępne parametry i analiza w main.tex, bez freeze. Rachunek lokalny w `analysis/local_gate.py` nie sprawdza H1. M0/M1 PARTIAL; brak GO, wyników trajektorii i danych ludzi.
