# MSC-AFFECT-P02 — Fuzja afektu z kalibracją pewności przy awarii modalności

**Program:** `arc-ai` · **obszar:** `representation-learning` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PLANNED`.

## Projekt badania

**Przedmiot:** Fuzja afektu z kalibracją pewności przy awarii modalności.

- **Proponowany wynik główny:** Wybrano ridge jednomodalny i prostą późną fuzję z wagami wiarygodności. Wynik główny: sparowana różnica MSE na wszystkich próbach, z predykcją średniej treningowej po odmowie. Rozłączne osoby w treningu, kalibracji i teście; brak legalnych zsynchronizowanych danych oznacza brak estymowalności.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Rozstrzygnięcie metodologiczne (2026-12-13)

Wybrano ridge jednomodalny i prostą późną fuzję z wagami wiarygodności. Wynik główny: sparowana różnica MSE na wszystkich próbach, z predykcją średniej treningowej po odmowie. Rozłączne osoby w treningu, kalibracji i teście; brak legalnych zsynchronizowanych danych oznacza brak estymowalności. Szczegóły estymandu i walidacji w main.tex oraz study.yaml. Wykonalność, prawa i zamrożenie protokołu pozostają do weryfikacji; brak wyników.

## Rozwinięcie metodologiczne (2026-12-23)

[Manuskrypt 0.1.2](main.tex) określa stratę kwadratową fuzji, warunki przyrostu i kontrprzykłady, proponowany podział grupowy, kalibrację stanu jakości (cross-fitting na osobach kalibracyjnych), kontrolę metadanych i parowany replay bez etykiety awarii w predyktorach. Nie zmieniono głównego estymandu MSE, statusów G0/M0–M6 ani bramki G0. Parametry i precyzja pozostają do zamrożenia po kwalifikacji źródła. Nie wykonano pomiarów.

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

Kanoniczny projekt prowadzi ARC AI. [Zachowany plan źródłowy P02](source_plan.md) stanowi zapis dawnego programu ARC Affective; odnośniki w tym pliku mają charakter historyczny. [Archiwum dokumentacji](../../archive/arc-affective/README.md) zawiera mapę migracji.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
