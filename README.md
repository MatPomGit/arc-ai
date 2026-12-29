# ARC AI

**Program naukowy dotyczący metod sztucznej inteligencji i adaptacyjnych systemów obliczeniowych.**

Badania obejmują reprezentacje sygnałów EEG, uczenie multimodalne, odporność na uszkodzenia sensorów, Edge AI, ochronę prywatności, synchronizację czasową, ocenę polityk adaptacyjnych oraz niezawodne systemy asystujące. Głównym kryterium przypisania pracy jest nowy wkład metodologiczny lub algorytmiczny, nie samo wykorzystanie AI.

## Manuskrypty i koncepcje

[Rejestr MSC](config/papers-v2.json) rozróżnia stan badań od etapu przygotowania publikacji. [Katalog artykułów](manuscripts/README.md) przedstawia indywidualne prace i ich zakres. Każda lokalna pozycja ma folder z `main.tex` i kanonicznym `article.yaml` (metadane, hipotezy, plan i dowody). Rejestr MSC stanowi zgodny indeks programu. Brak wyników oznaczono jawnie, a przytoczone źródła pierwotne nie są traktowane jako wykonana walidacja.

## Budowanie PDF

Na Windows uruchom `build-pdfs.bat` z katalogu repozytorium (lub z Eksploratora). Wymagania: Python 3.10+, LaTeX z `latexmk`, `pdflatex`, `biber` i pakietami APA oraz `pdfinfo` (Poppler) w PATH. Na pozostałych systemach: `python3 scripts/compile_arc_ai_manuscripts.py --update-manuscript-pdfs`.

Każda lokalna praca jest kompilowana osobno, w nowym katalogu pod `build/pdfs-<identyfikator>/`. Po udanej kompilacji i walidacji PDF przez `pdfinfo` skrypt atomowo zastępuje jej `manuscripts/MSC-*/MSC-*.pdf`. Nieudana kompilacja pozostawia poprzedni PDF bez zmian i nie przerywa pozostałych prac. Plik zablokowany przez przeglądarkę PDF zachowuje poprzednią wersję, a nowy kandydat pozostaje w build/. Skrypt zwraca niezerowy kod, jeśli choć jedna praca nie została zaktualizowana. Nie modyfikuje źródeł, nie tworzy commitów, nie publikuje na Pages. Domyślne wywołanie kompilatora bez opcji nadal służy wyłącznie walidacji CI.

## Linie badawcze

Opis zakresu znajduje się w [RESEARCH.md](RESEARCH.md), a [klasyfikacja tematów](config/research-lines.json) wskazuje osiem linii badawczych: EEG, fuzja, Edge AI, adaptacja, synchronizacja, AAL, agenci i transfer między domenami.

## Reprodukowalność

[Zasady odtwarzalności](REPRODUCIBILITY.md) i [architektura](ARCHITECTURE.md) rozdzielają źródła naukowe od kodu aplikacyjnego oraz zasobów pomiarowych. Dotychczasowe prace zachowują odniesienia do historycznych commitów. Szkice nie stanowią potwierdzenia uzyskania wyników, formalnej prerejestracji ani decyzji redakcyjnej.

[Strona informacyjna](site/index.md) pozostaje oddzielona od katalogów badawczych; wpisy `public_listing=false` nie są automatycznie umieszczane na stronie programu.

## Wykonywalne protokoły P01 i P08

[Sklonowane źródła metod badawczych](research/affective/README.md) obejmują kod Python, testy i raporty QC dla `MSC-AFFECT-P01` oraz `MSC-AFFECT-P08`, zachowane z historycznego `arc-affective` bez modyfikacji treści. [Manifest 52 plików](research/affective/source_manifest.json) wiąże każdy plik z dokładnym Git blob SHA. Testy CI sprawdzają integralność i uruchamiają deterministyczne scenariusze syntetyczne; nie stanowią walidacji na rzeczywistym EEG ani pomiarów czasu wykonania urządzenia.
