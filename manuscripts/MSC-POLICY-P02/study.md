# MSC-POLICY-P02 — Stronniczość oceny polityk adaptacyjnych przy brakach pomiaru zależnych od interwencji

**Program:** `arc-ai` · **obszar:** `adaptive-policy-evaluation-mnar` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_PROGRAM_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Stronniczość oceny polityk adaptacyjnych przy brakach pomiaru zależnych od interwencji.

- **Proponowany wynik główny:** Wybrano częściową identyfikację przy MNAR: przedział [L,L+M] dla wyniku [0,1] przy spełnionych warunkach identyfikacji leczenia. IPW wyłącznie warunkowo przy MAR i positivity. Główny wynik: pokrycie prawdziwej wartości przedziałem z niepewnością próbkowania; szerokość pomocniczo. Python: cztery uzupełnienia dają granice 0,25 i 0,75.
- **Zakres i odrębność:** Wkład metodologiczny dotyczy MNAR związanego z decyzją; nie ogólne kontrfaktyczne porównanie adaptacji XR.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AFFECT-P02`, `MSC-AFFECT-P06`, `MSC-AAL-P05`, `MSC-POLICY-P01`, `MSC-AR-P20`.

## Warunkowe rozstrzygnięcie T01 (2026-12-13)

Wybrano częściową identyfikację przy MNAR: przedział [L,L+M] dla wyniku [0,1] przy spełnionych warunkach identyfikacji leczenia. IPW wyłącznie warunkowo przy MAR i positivity. Główny wynik: pokrycie prawdziwej wartości przedziałem z niepewnością próbkowania; szerokość pomocniczo. Python: cztery uzupełnienia dają granice 0,25 i 0,75. Szczegóły w main.tex i study.yaml. Nie aktywowano badania; protokół niezamrożony.

## Stanowisko badawcze

**`ST-00`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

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

## Diagnostyka T01 (2026-12-23, PARTIAL)

Wyprowadzono konserwatywny przedział jednoczesny Hoeffdinga dla znanych ograniczonych wag i niezależnych trajektorii. Ustalono diagnostycznie 18 dokładnie enumerowanych rozkładów liczności, nie zamrożony benchmark; wyniki i kod w results/finite_sample_bounds.csv oraz analysis/finite_sample_bounds.py. H1/H2 i status DEFER bez zmian; propozycja planu w main.tex wymaga decyzji właściciela.
