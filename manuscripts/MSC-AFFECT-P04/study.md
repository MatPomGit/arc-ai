# MSC-AFFECT-P04 — Nieutrwalająca obrazu twarzy analiza zachowań na urządzeniu

**Program:** `arc-ai` · **obszar:** `privacy-ml` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PLANNED`.

## Projekt badania

**Przedmiot:** Nieutrwalająca obrazu twarzy analiza zachowań na urządzeniu.

- **Proponowany wynik główny:** Wybrano obserwowalne jednostki działania twarzy (AU), nie emocje. Główna miara: różnica macro-F1 dla z góry wskazanych AU, przy identycznej retencji i rozłącznych tożsamościach. Landmarki + regresja logistyczna wobec kompaktowego modelu obrazu. Audyt braku utrwalania pikseli nie oznacza anonimizacji.
- **Zakres i odrębność:** Wstępny przegląd i kwalifikacja kandydatów w [P04-evidence.md](results/P04-evidence.md); wkład porównawczy warunkowy, bez twierdzenia o pierwszeństwie.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Rozstrzygnięcie metodologiczne (2026-12-13)

Wybrano obserwowalne jednostki działania twarzy (AU), nie emocje. Główna miara: różnica macro-F1 dla z góry wskazanych AU, przy identycznej retencji i rozłącznych tożsamościach. Landmarki + regresja logistyczna wobec kompaktowego modelu obrazu. Audyt braku utrwalania pikseli nie oznacza anonimizacji. Szczegóły estymandu i walidacji w main.tex oraz study.yaml. Wykonalność, prawa i zamrożenie protokołu pozostają do weryfikacji; brak wyników.

## Kwalifikacja M0 (2026-12-14)

Aff-Wild2 warunkowo, DISFA jako laboratoryjny wariant rezerwowy, AFEW-VA wykluczony z głównego estymandu AU. Kandydaci: FaceMesh V2 i regresja logistyczna wobec MobileNetV3-Small bez wag zewnętrznych. Porównanie całych konfiguracji, nie izolowanego efektu reprezentacji. Wymagane prawa, lokalne etykiety, rozłączność osób i licencje kompletnych artefaktów pozostają niepotwierdzone. Szczegóły w dowodzie M0; brak GO, zamrożenia protokołu i wyników.

## Stanowisko badawcze

**`ST-02`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

Nie wskazano konkretnej aplikacji w zatwierdzonej do audytu mapie APP–MSC. Implementacja wymaga odrębnej decyzji.

## Biblioteki

Nie ma udokumentowanej krawędzi APP→LIB dla tej pracy. Potrzebny przegląd potrzeb technicznych przed dodaniem zależności.

## Proweniencja i warunki realizacji

Kanoniczny projekt prowadzi ARC AI. [Zachowany plan źródłowy P04](source_plan.md) stanowi zapis dawnego programu ARC Affective; odnośniki w tym pliku mają charakter historyczny. [Archiwum dokumentacji](../../archive/arc-affective/README.md) zawiera mapę migracji.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
