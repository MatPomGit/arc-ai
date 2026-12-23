# Roadmap: MSC-AAL-P10: Minimalny zestaw sensorów

Wersja 0.1.8, 2026-12-23. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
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

Następne zadanie: odbiór projektu T02 po integracji warunkowego GO T01; aktywacja badań wymaga odrębnej zgody. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## T01: częściowy audyt identyfikowalności (2026-12-13)

Baza: [exact SHA 6f3c4b2ba278e3f288a481fee9af01f47e1cf26f](https://github.com/MatPomGit/arc-ai/tree/6f3c4b2ba278e3f288a481fee9af01f47e1cf26f). Porównano estymandy P03, P10 i P11. P03 dotyczy skuteczności detekcji anomalii przy danej infrastrukturze; P10 dotyczy minimalizacji liczby sensorów z warunkiem rozróżnialności klas aktywności, niezależnym od klasyfikatora; P11 dotyczy tożsamości mieszkańca. Dobór sensorów jest już przedmiotem badań [Cook i Holder](https://pmc.ncbi.nlm.nih.gov/articles/PMC3134372/), a problem minimalnego zbioru testów jest klasyczny ([On Minimizing a Set of Tests](https://doi.org/10.1137/0906067)). Nie deklarować nowości samej optymalizacji ani odporności na braki; potencjalny wkład to zastosowanie formalnego warunku rozróżnialności po awarii do konkretnych śladów ADL i analiza niewykonalności. Przegląd ukierunkowany, nie systematyczny.

Dla skończonych deterministycznych śladów, znanej awarii typu erasure i każdej pary śladów różnych klas minimalny zestaw musi zawierać co najmniej dwa sensory rozróżniające tę parę. Jest to konieczne i wystarczające dla jednoznaczności po dowolnym pojedynczym usunięciu sensora. Przyjęty kierunek: wyczerpujące przeszukiwanie małych instancji jako orakl, prosty zachłanny multicover jako komparator; MILP dopiero jeśli rozmiar wymaga. Nie stosować głębokiego uczenia do dowodzenia identyfikowalności. Warunek nie obejmuje niewykrytego błędnego pomiaru ani niepełnej przestrzeni dopuszczalnych śladów.

Kontrola konstrukcyjna wykonana w Pythonie (itertools, bez danych empirycznych): cztery sygnatury 000, 011, 101, 110; sześć par i osiem podzbiorów trzech sensorów. Porównano dla każdego podzbioru warunek co najmniej dwóch różnic z jawnym usunięciem każdego sensora oraz przypadkiem bez awarii; zgodność 8/8, jedyne rozwiązanie wykonalne to wszystkie trzy sensory. To kontrola przykładu matematycznego, nie benchmark ADL ani potwierdzenie generalizacji. Dla dowolnej pary z mniej niż dwiema różnicami w pełnym zestawie instancja jest niewykonalna. Brak danych i licencji oraz pełnego przeglądu pozostaje do weryfikacji. T01 PARTIAL; bez GO, aktywacji i zmian estymandu przed odbiorem.

E4.0 (PR #89, E3-89-01): ujednolicono hipotezy, znaną pojedynczą erasure i minimalną wykonalną liczbę sensorów w main.tex oraz study.md z istniejącym study.yaml. Dowód i kontrola konstrukcyjna zachowane; T01 PARTIAL, brak aktywacji.

## T01: rozstrzygnięcie odrębności i wykonalności (2026-12-14)

Baza: [92ac0687fb837130c5a729d1232c115d4d6f265f](https://github.com/MatPomGit/arc-ai/tree/92ac0687fb837130c5a729d1232c115d4d6f265f). PR #89 scalony; #90 zastąpiony przez #89. Porównano aktualne study.yaml P03, P10 i P11. P03: różnica czułości zdarzeniowej przy porównywalnym obciążeniu fałszywymi alarmami; P11: odsetek błędnych alertów imiennych przy porównywalnym pokryciu; P10: minimalna liczba sensorów spełniających formalną separację klas ADL po znanej erasure. Odrębne estymandy i jednostki analizy; brak potrzeby modelu klasyfikacyjnego w P10.

Uzupełniono ukierunkowany przegląd: [Cook i Holder, 2011](https://doi.org/10.1002/widm.20) (dobór sensorów ADL), [Sela Perelman i in., 2016](https://doi.org/10.1016/j.automatica.2016.06.005) (minimum test cover w lokalizacji usterek), [Junnila i Laihonen, 2020](https://doi.org/10.1016/j.aam.2019.101938) (identifying codes i awarie sensorów), [Using Graphs to Perform Effective Sensor-Based Human Activity Recognition in Smart Homes, 2024](https://doi.org/10.3390/s24123944) (F1 przy brakujących kanałach). Wkład: ograniczone zastosowanie i ocena multicover na klasach ADL, koszt redundancji względem separacji bez awarii oraz jawne przypadki niewykonalne; nie nowy algorytm, nie nowość odporności. Przegląd ukierunkowany, nie systematyczny, bez twierdzenia o pierwszeństwie. Warunek jednej różnicy dla braku awarii oraz dwóch dla znanej pojedynczej erasure wynika bezpośrednio z istniejącego dowodu; nie uruchamiano benchmarku.

Kandydat do walidacji zewnętrznej: [CASAS raw v1, 23.07.2025](https://doi.org/10.5281/zenodo.16343844). Metadane: 49 gospodarstw, pliki per gospodarstwo, PIR i kontaktrony, oryginalne ID i mapowanie regionów, CC BY 4.0; archiwum rawdata.zip MD5 4ec752e9a6390bda88d533672899c7c7 (deklaracja wydawcy, nie lokalna kontrola). Nie pobierano ani nie analizowano śladów. Przed wykorzystaniem: potwierdzić etykiety, granice epizodów, wspólną definicję klas, dostępność kanałów i niezależność układów; rozstrzygnąć prywatność, podstawę przetwarzania i magazyn zgodnie z polityką danych oraz #21. Brak zdarzenia nie oznacza awarii. Empiryczna separacja próby nie dowodzi kompletności przestrzeni śladów. Walidacja rzeczywista może pozostać odroczona.

Rekomendacja metodologiczna: warunkowe GO dla syntetycznej, skończonej ścieżki metodologicznej po odbiorze T01; bez aktywacji, zamrożenia protokołu, zmiany statusu concept/deferred i bez zgody na benchmark. T01 pozostaje PARTIAL do weryfikacji exact HEAD; T02 do odrębnego odbioru. Issues #20/#21 pozostają otwarte. Pełny audit-live i kwalifikacja danych: UNAVAILABLE/NOT_RUN odpowiednio; brak nowych kosztów.

E4.0 (PR #96, E3-96-01–03; baza recenzji `cb5d2ceec6b67514f92d5de802e769590f0337d2`): uzupełniono siedem zweryfikowanych rekordów bibliograficznych, APA/biber i spójne cytowania; poprawiono metadane Junnila/Laihonen oraz Sela Perelman. Zdefiniowano koszt redundancji i utratę wykonalności, przypadki zerowej różnicy i pustego zbioru par, warunek bez awarii oraz okna bez przecieku etykiet. Zachowano główny estymand; dodano P11 w study.md, rozdzielono twierdzenie i cele ewaluacji. Odbiór E5 wymaga kontroli spójności i kompilacji finalnego HEAD. T01 PARTIAL, brak aktywacji i benchmarku.

E4.0 (E5-96-01, PR #96): na podstawie [logu CI](https://github.com/MatPomGit/arc-ai/actions/runs/49339315715/job/151829845011) dla `2b18eb05a1da5e5e648c91e36aeffe4559e05b63` uzupełniono wyłącznie zależności wspólnej kompilacji o texlive-latex-extra (csquotes), texlive-bibtex-extra (biblatex APA) i biber wraz z kontrolą ich obecności. Bez zmian uprawnień, triggerów, izolacji, zakresu testów ani kryteriów CI. Skrócono i podzielono akapit literaturowy oraz dodano 1em emergencystretch; brak zmian merytorycznych. Nowy HEAD wymaga pozytywnej kompilacji i CI. T01 PARTIAL, brak aktywacji badań.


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
