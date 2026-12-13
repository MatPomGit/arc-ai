# Roadmap: MSC-AAL-P11: Atrybucja mieszkańca

Wersja 0.1.4, 2026-12-13. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P10 i POLICY-P01. | brak | PARTIAL |
| T02 | Uzgodnić rozdzielenie atrybucji od klasyfikacji czynności; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować wieloosobowe sceny z permutacjami tożsamości; testy orakla. | T02 | BLOCKED |
| T04 | Sprawdzić przypadki nierozróżnialne i niezależność gospodarstw; raport. | T03 | BLOCKED |
| T05 | Ocenić rozłączne układy mieszkańców; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Sprawdzić błędne adresowanie i odrębność alertu ogólnego; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## T01: częściowy audyt atrybucji (2026-12-13)

Baza: [exact SHA 6f3c4b2ba278e3f288a481fee9af01f47e1cf26f](https://github.com/MatPomGit/arc-ai/tree/6f3c4b2ba278e3f288a481fee9af01f47e1cf26f). P10 dotyczy doboru infrastruktury dla rozróżnienia aktywności, POLICY-P01 transferu abstencji przy zmiennych kosztach, P11 natomiast rozróżnienia anonimowego śladu aktywności od tożsamości adresata. Atrybucja zdarzeń mieszkańcom jest istniejącym problemem ([Crandall i Cook, 2009](https://doi.org/10.3233/AIS-2009-0041); [sMRT](https://pmc.ncbi.nlm.nih.gov/articles/PMC7423766/)), nie nowością samą w sobie. Potencjalny wkład: granica błędnego adresowania przy permutacyjnie nierozróżnialnej tożsamości i porównanie selektywnej polityki z prostym progiem posterioru. Przegląd ukierunkowany, nie systematyczny.

Kontrprzykład: dwa równoprawdopodobne stany A i B dają identyczną całą historię dostępną metodzie, lecz wymagają różnych adresatów. Dowolna decyzja personalizująca, także losowa niezależnie od prawdy, ma warunkowe ryzyko 1/2. Jeżeli pokrycie atrybucją w tej klasie to c, błędnie adresowane alerty na zdarzenie wynoszą c/2; odmowa usuwa błędne adresowanie kosztem zerowego pokrycia. Kontrola Python: decyzja A, B lub abstencja na dwóch równoważnych stanach; odpowiednio (pokrycie, błąd na zdarzenie) = (1, 0.5), (1, 0.5), (0, 0); wszystkie trzy asercje zgodne z granicą. Nie jest to empiryczny benchmark ani twierdzenie o częstości tych stanów. Dla nierównych priorów granica warunkowa to 1 minus największe prawdopodobieństwo posterioru; symetria musi dotyczyć całego wejścia i dostępnych kotwic tożsamości. Identyfikator anonimowej trajektorii nie jest potwierdzoną tożsamością osoby.

Rekomendowany minimalny kierunek: jawny zbiór zgodnych adresatów i abstencja przy niejednoznaczności, wymuszona atrybucja oraz prosty skalibrowany próg posterioru jako komparatory, niezależna prawda symulacyjna. Alert ogólny pozostaje oddzielnym kanałem, nie wliczać go jako poprawnego alertu personalizowanego. Dane z CASAS i dokładność etykiet tożsamości wymagają sprawdzenia praw i niezależności gospodarstw; nie zakładać, że anonimowe etykiety ścieżek są tożsamością. T01 PARTIAL, brak decyzji GO i aktywacji; T02 dopiero po odbiorze.

E4.0 (PR #89, E3-89-02): ujednolicono estymand pokrycia akceptacją, pokrycie poprawne i ryzyko warunkowe oraz ograniczono hipotezę wobec progu estymowanego posterioru. Próg prawdziwego posterioru jest oraklem, a wymuszona atrybucja referencją pełnego pokrycia. T01 PARTIAL; kwalifikacja danych i precyzja przed zamrożeniem.
