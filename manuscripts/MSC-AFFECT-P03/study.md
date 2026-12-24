# MSC-AFFECT-P03 — Estymacja obciążenia osobniczego z kontrolą dryfu między sesjami

**Program:** `arc-ai` · **obszar:** `online-learning` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PLANNED`.

## Projekt badania

**Przedmiot:** Estymacja obciążenia osobniczego z kontrolą dryfu między sesjami.

- **Proponowany wynik główny:** Wybrano ridge i prosty detektor dryfu, porównanie z okresową aktualizacją przy identycznym budżecie etykiet. Wynik główny: MAE w predykcji chronologicznej, agregowane w osobie. Najpierw legalne dane wtórne; historyczne N=1–3 nie stanowi próby populacyjnej ani zgody na rekrutację. Nowa próba wymaga osobnego projektu z N zaokrąglonym do 20.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Rozstrzygnięcie metodologiczne (2026-12-13)

Wybrano ridge i prosty detektor dryfu, porównanie z okresową aktualizacją przy identycznym budżecie etykiet. Wynik główny: MAE w predykcji chronologicznej, agregowane w osobie. Najpierw legalne dane wtórne; historyczne N=1–3 nie stanowi próby populacyjnej ani zgody na rekrutację. Nowa próba wymaga osobnego projektu z N zaokrąglonym do 20. Szczegóły estymandu i walidacji w main.tex oraz study.yaml. Wykonalność, prawa i zamrożenie protokołu pozostają do weryfikacji; brak wyników.

## Rozwinięcie metodologiczne (2026-12-23)

[Manuskrypt 0.1.2](main.tex) formalizuje jeden pakiet dwóch etykiet w czterech sesjach, warunkowe opóźnienie aktualizacji, granicę identyfikowalności dla trzech sesji, alarm z cech dostępnych przed etykietą, wspólny ridge i sparowane MAE. MobileStress pozostaje kandydatem warunkowym; COG-BCI nie zastępuje kontrastu czasu aktualizacji przy równym zużyciu. Przykłady liczbowe są deterministycznym rachunkiem, nie danymi. G0 wymaga uprawnień, weryfikacji chronologii i bezpiecznych agregatów; protokół niezamarznięty.

## Stanowisko badawcze

**`ST-01`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-eeg-neurolyze`** (`APP-ARC-03`): rola `SIGNAL_SOURCE`, decyzja `DEVICE_RIGHTS`; status repozytorium `ALTERNATE_EXISTING_APP`, istniejący odpowiednik `eeg-neurolyze`.
- **`app-eye-desktop`** (`APP-ARC-05`): rola `SIGNAL_SOURCE`, decyzja `DEVICE_RIGHTS`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-eeg-neurolyze`, `app-eye-desktop`. Brak potwierdzonej integracji.
- **`lib-eye`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-eye-desktop`. Brak potwierdzonej integracji.
- **`lib-sig`**: status `RENAMED_PARTIAL_CORE`, proponowana zależność przez `app-eeg-neurolyze`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-eeg-neurolyze`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-eye-desktop`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Kanoniczny projekt prowadzi ARC AI. [Zachowany plan źródłowy P03](source_plan.md) stanowi zapis dawnego programu ARC Affective; odnośniki w tym pliku mają charakter historyczny. [Archiwum dokumentacji](../../archive/arc-affective/README.md) zawiera mapę migracji.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
