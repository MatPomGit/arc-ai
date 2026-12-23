# Roadmap: MSC-AAL-P10: Minimalny zestaw sensorów

Wersja 0.1.9, 2026-12-23. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). ROADMAP.md: kanoniczne zadania, statusy i dowody; Issues: usterki, blokady i zależności.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P03/P11 i zwykłego feature selection. | brak | GO_CONDITIONAL |
| T02 | Uzgodnić warunki identyfikowalności po awarii; protokół. | T01 GO | PARTIAL |
| T03 | Przygotować klasy równoważności obserwacji i małe instancje kontrolne; testy. | T02 | BLOCKED |
| T04 | Sprawdzić kontrprzykłady nierozróżnialności i wykonalność optymalizacji; raport. | T03 | BLOCKED |
| T05 | Zweryfikować konfiguracje na rozłącznych układach i awariach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Udokumentować granice optimum i przypadki niewykonalne; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: odbiór T02 po integracji T01. Odbiór: dowód i exact SHA. Aktywacja IDEA/HOLD wymaga odrębnej zgody właściciela.

## T01: częściowy audyt identyfikowalności (2026-12-13)

Baza: [exact SHA 6f3c4b2ba278e3f288a481fee9af01f47e1cf26f](https://github.com/MatPomGit/arc-ai/tree/6f3c4b2ba278e3f288a481fee9af01f47e1cf26f). Porównano estymandy P03, P10 i P11. P03 dotyczy skuteczności detekcji anomalii przy danej infrastrukturze; P10 dotyczy minimalizacji liczby sensorów z warunkiem rozróżnialności klas aktywności, niezależnym od klasyfikatora; P11 dotyczy tożsamości mieszkańca. Dobór sensorów jest już przedmiotem badań [Cook i Holder](https://pmc.ncbi.nlm.nih.gov/articles/PMC3134372/), a problem minimalnego zbioru testów jest klasyczny ([On Minimizing a Set of Tests](https://doi.org/10.1137/0906067)). Nie deklarować nowości samej optymalizacji ani odporności na braki; potencjalny wkład to zastosowanie formalnego warunku rozróżnialności po awarii do konkretnych śladów ADL i analiza niewykonalności. Przegląd ukierunkowany, nie systematyczny.

Dla skończonych deterministycznych śladów, znanej awarii typu erasure i każdej pary śladów różnych klas minimalny zestaw musi zawierać co najmniej dwa sensory rozróżniające tę parę. Jest to konieczne i wystarczające dla jednoznaczności po dowolnym pojedynczym usunięciu sensora. Przyjęty kierunek: wyczerpujące przeszukiwanie małych instancji jako orakl, prosty zachłanny multicover jako komparator; MILP dopiero jeśli rozmiar wymaga. Nie stosować głębokiego uczenia do dowodzenia identyfikowalności. Warunek nie obejmuje niewykrytego błędnego pomiaru ani niepełnej przestrzeni dopuszczalnych śladów.

Kontrola Python (itertools): sygnatury 000, 011, 101, 110; 6 par, 8 podzbiorów. Warunek dwóch różnic i jawne usunięcie każdego sensora oraz brak awarii: zgodność 8/8; jedyne rozwiązanie: 3 sensory. Kontrola matematyczna, nie benchmark ani dowód generalizacji. Para z mniej niż dwiema różnicami w pełnym zestawie certyfikuje niewykonalność. Dane, licencje i pełny przegląd niezweryfikowane. Historyczny stan T01 PARTIAL, bez GO i aktywacji.

E4.0 (PR #89, E3-89-01): ujednolicono hipotezy, znaną pojedynczą erasure i minimalną wykonalną liczbę sensorów w main.tex oraz study.md z istniejącym study.yaml. Dowód i kontrola konstrukcyjna zachowane; T01 PARTIAL, brak aktywacji.

## T01: rozstrzygnięcie odrębności i wykonalności (2026-12-14)

Baza: [92ac0687fb837130c5a729d1232c115d4d6f265f](https://github.com/MatPomGit/arc-ai/tree/92ac0687fb837130c5a729d1232c115d4d6f265f). PR #89 scalony; #90 zastąpiony przez #89. Porównano aktualne study.yaml P03, P10 i P11. P03: różnica czułości zdarzeniowej przy porównywalnym obciążeniu fałszywymi alarmami; P11: odsetek błędnych alertów imiennych przy porównywalnym pokryciu; P10: minimalna liczba sensorów spełniających formalną separację klas ADL po znanej erasure. Odrębne estymandy i jednostki analizy; brak potrzeby modelu klasyfikacyjnego w P10.

Uzupełniono ukierunkowany przegląd: [Cook i Holder, 2011](https://doi.org/10.1002/widm.20) (dobór sensorów ADL), [Sela Perelman i in., 2016](https://doi.org/10.1016/j.automatica.2016.06.005) (minimum test cover w lokalizacji usterek), [Junnila i Laihonen, 2020](https://doi.org/10.1016/j.aam.2019.101938) (identifying codes i awarie sensorów), [Using Graphs to Perform Effective Sensor-Based Human Activity Recognition in Smart Homes, 2024](https://doi.org/10.3390/s24123944) (F1 przy brakujących kanałach). Wkład: ograniczone zastosowanie i ocena multicover na klasach ADL, koszt redundancji względem separacji bez awarii oraz jawne przypadki niewykonalne; nie nowy algorytm, nie nowość odporności. Przegląd ukierunkowany, nie systematyczny, bez twierdzenia o pierwszeństwie. Warunek jednej różnicy dla braku awarii oraz dwóch dla znanej pojedynczej erasure wynika bezpośrednio z istniejącego dowodu; nie uruchamiano benchmarku.

Kandydat: [CASAS raw v1, 23.07.2025](https://doi.org/10.5281/zenodo.16343844), 49 gospodarstw, PIR/kontaktrony, ID i regiony, CC BY 4.0; rawdata.zip MD5 4ec752e9a6390bda88d533672899c7c7 (deklaracja wydawcy). Bez pobierania. Przed użyciem sprawdzić etykiety, epizody, klasy, kanały, niezależność układów, prywatność, podstawę przetwarzania i magazyn (#21). Brak zdarzenia nie oznacza awarii; separacja próby nie dowodzi kompletności przestrzeni śladów.

Rekomendacja metodologiczna: warunkowe GO dla syntetycznej, skończonej ścieżki metodologicznej po odbiorze T01; bez aktywacji, zamrożenia protokołu, zmiany statusu concept/deferred i bez zgody na benchmark. T01 pozostaje PARTIAL do weryfikacji exact HEAD; T02 do odrębnego odbioru. Issues #20/#21 pozostają otwarte. Pełny audit-live i kwalifikacja danych: UNAVAILABLE/NOT_RUN odpowiednio; brak nowych kosztów.

E4.0 ([PR #96](https://github.com/MatPomGit/arc-ai/pull/96), E3-96-01–03; baza `cb5d2ceec6b67514f92d5de802e769590f0337d2`): siedem rekordów bibliografii, APA/biber, korekty metadanych i cytowań; koszt redundancji, utrata wykonalności, przypadki brzegowe i okna bez przecieku etykiet. Estymand zachowany, T01 PARTIAL; odbiór wymagał kompilacji i CI.

E4.0 (E5-96-01, PR #96): [log CI](https://github.com/MatPomGit/arc-ai/actions/runs/49339315715/job/151829845011), SHA `2b18eb05a1da5e5e648c91e36aeffe4559e05b63`: dodano texlive-latex-extra, texlive-bibtex-extra i biber; korekta składu, bez zmian merytorycznych ani osłabienia CI.


## T01: odbiór warunkowy (2026-12-23)

Baza odbioru: [exact HEAD d06fff21acc2cf2ac5791a7230d26b54a30652d2](https://github.com/MatPomGit/arc-ai/tree/d06fff21acc2cf2ac5791a7230d26b54a30652d2); ARC research contract na main: success. [PR #89](https://github.com/MatPomGit/arc-ai/pull/89) i [PR #96](https://github.com/MatPomGit/arc-ai/pull/96) scalone. Odrębność estymandu i ograniczony wkład metodologiczny zaakceptowane warunkowo dla skończonej ścieżki syntetycznej. GO nie stanowi zgody na aktywację badań. Kwalifikacja CASAS NOT_RUN, audit-live UNAVAILABLE, #20/#21 otwarte. Odbiór zapisu wymaga CI właściwego PR; lokalne walidatory NOT_RUN.

## T02: projekt protokołu (niezamrożony)

Jednostka analizy: instancja skończonej przestrzeni śladów i konfiguracji sensorów. Zachować definicje i estymand study.yaml. Orakl: dokładna enumeracja; komparator: zachłanny multicover. Separacja bez awarii i po znanej pojedynczej erasure oceniana oddzielnie. Niewykonalność raportować odrębnie od kosztu redundancji; zachować przypadki brzegowe z T01. Projekt wymaga odbioru przed T03. Nie uruchomiono benchmarku, nie pobrano danych, nie zamrożono protokołu. Status concept/deferred bez zmian.

## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; kontrprzykłady nierozróżnialności, niezależne układy i awarie, granice optimum. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
