# Roadmap: MSC-AAL-P10: Minimalny zestaw sensorów

Wersja 0.1.4, 2026-12-13. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P03/P11 i zwykłego feature selection. | brak | PARTIAL |
| T02 | Uzgodnić warunki identyfikowalności po awarii; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować klasy równoważności obserwacji i małe instancje kontrolne; testy. | T02 | BLOCKED |
| T04 | Sprawdzić kontrprzykłady nierozróżnialności i wykonalność optymalizacji; raport. | T03 | BLOCKED |
| T05 | Zweryfikować konfiguracje na rozłącznych układach i awariach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Udokumentować granice optimum i przypadki niewykonalne; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## T01: częściowy audyt identyfikowalności (2026-12-13)

Baza: [exact SHA 6f3c4b2ba278e3f288a481fee9af01f47e1cf26f](https://github.com/MatPomGit/arc-ai/tree/6f3c4b2ba278e3f288a481fee9af01f47e1cf26f). Porównano estymandy P03, P10 i P11. P03 dotyczy skuteczności detekcji anomalii przy danej infrastrukturze; P10 dotyczy minimalizacji liczby sensorów z warunkiem rozróżnialności klas aktywności, niezależnym od klasyfikatora; P11 dotyczy tożsamości mieszkańca. Dobór sensorów jest już przedmiotem badań [Cook i Holder](https://pmc.ncbi.nlm.nih.gov/articles/PMC3134372/), a problem minimalnego zbioru testów jest klasyczny ([On Minimizing a Set of Tests](https://doi.org/10.1137/0906067)). Nie deklarować nowości samej optymalizacji ani odporności na braki; potencjalny wkład to zastosowanie formalnego warunku rozróżnialności po awarii do konkretnych śladów ADL i analiza niewykonalności. Przegląd ukierunkowany, nie systematyczny.

Dla skończonych deterministycznych śladów, znanej awarii typu erasure i każdej pary śladów różnych klas minimalny zestaw musi zawierać co najmniej dwa sensory rozróżniające tę parę. Jest to konieczne i wystarczające dla jednoznaczności po dowolnym pojedynczym usunięciu sensora. Przyjęty kierunek: wyczerpujące przeszukiwanie małych instancji jako orakl, prosty zachłanny multicover jako komparator; MILP dopiero jeśli rozmiar wymaga. Nie stosować głębokiego uczenia do dowodzenia identyfikowalności. Warunek nie obejmuje niewykrytego błędnego pomiaru ani niepełnej przestrzeni dopuszczalnych śladów.

Kontrola konstrukcyjna wykonana w Pythonie (itertools, bez danych empirycznych): cztery sygnatury 000, 011, 101, 110; sześć par i osiem podzbiorów trzech sensorów. Porównano dla każdego podzbioru warunek co najmniej dwóch różnic z jawnym usunięciem każdego sensora oraz przypadkiem bez awarii; zgodność 8/8, jedyne rozwiązanie wykonalne to wszystkie trzy sensory. To kontrola przykładu matematycznego, nie benchmark ADL ani potwierdzenie generalizacji. Dla dowolnej pary z mniej niż dwiema różnicami w pełnym zestawie instancja jest niewykonalna. Brak danych i licencji oraz pełnego przeglądu pozostaje do weryfikacji. T01 PARTIAL; bez GO, aktywacji i zmian estymandu przed odbiorem.

E4.0 (PR #89, E3-89-01): ujednolicono hipotezy, znaną pojedynczą erasure i minimalną wykonalną liczbę sensorów w main.tex oraz study.md z istniejącym study.yaml. Dowód i kontrola konstrukcyjna zachowane; T01 PARTIAL, brak aktywacji.
