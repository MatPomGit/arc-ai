# Roadmap: MSC-AAL-P11: Atrybucja mieszkańca

Wersja 0.1.8, 2026-12-23. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P10 i POLICY-P01. | brak | COMPLETED (GO właściciela dla benchmarku syntetycznego) |
| T02 | Uzgodnić rozdzielenie atrybucji od klasyfikacji czynności; protokół. | T01 GO | READY |
| T03 | Przygotować wieloosobowe sceny z permutacjami tożsamości; testy orakla. | T02 | BLOCKED |
| T04 | Sprawdzić przypadki nierozróżnialne i niezależność gospodarstw; raport. | T03 | BLOCKED |
| T05 | Ocenić rozłączne układy mieszkańców; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Sprawdzić błędne adresowanie i odrębność alertu ogólnego; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T02, przygotowanie i zamrożenie protokołu syntetycznego po autoryzacji właściciela z 2026-12-23 i potwierdzonym scaleniu PR #97; nie powtarzać rozstrzygnięcia odrębności bez nowych przesłanek. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## T01: częściowy audyt atrybucji (2026-12-13)

Baza: [exact SHA 6f3c4b2ba278e3f288a481fee9af01f47e1cf26f](https://github.com/MatPomGit/arc-ai/tree/6f3c4b2ba278e3f288a481fee9af01f47e1cf26f). P10 dotyczy doboru infrastruktury dla rozróżnienia aktywności, POLICY-P01 transferu abstencji przy zmiennych kosztach, P11 natomiast rozróżnienia anonimowego śladu aktywności od tożsamości adresata. Atrybucja zdarzeń mieszkańcom jest istniejącym problemem ([Crandall i Cook, 2009](https://doi.org/10.3233/AIS-2009-0041); [sMRT](https://pmc.ncbi.nlm.nih.gov/articles/PMC7423766/)), nie nowością samą w sobie. Potencjalny wkład: granica błędnego adresowania przy permutacyjnie nierozróżnialnej tożsamości i porównanie selektywnej polityki z prostym progiem posterioru. Przegląd ukierunkowany, nie systematyczny.

Kontrprzykład: dwa równoprawdopodobne stany A i B dają identyczną całą historię dostępną metodzie, lecz wymagają różnych adresatów. Dowolna decyzja personalizująca, także losowa niezależnie od prawdy, ma warunkowe ryzyko 1/2. Jeżeli pokrycie atrybucją w tej klasie to c, błędnie adresowane alerty na zdarzenie wynoszą c/2; odmowa usuwa błędne adresowanie kosztem zerowego pokrycia. Kontrola Python: decyzja A, B lub abstencja na dwóch równoważnych stanach; odpowiednio (pokrycie, błąd na zdarzenie) = (1, 0.5), (1, 0.5), (0, 0); wszystkie trzy asercje zgodne z granicą. Nie jest to empiryczny benchmark ani twierdzenie o częstości tych stanów. Dla nierównych priorów granica warunkowa to 1 minus największe prawdopodobieństwo posterioru; symetria musi dotyczyć całego wejścia i dostępnych kotwic tożsamości. Identyfikator anonimowej trajektorii nie jest potwierdzoną tożsamością osoby.

Rekomendowany minimalny kierunek: jawny zbiór zgodnych adresatów i abstencja przy niejednoznaczności, wymuszona atrybucja oraz prosty skalibrowany próg posterioru jako komparatory, niezależna prawda symulacyjna. Alert ogólny pozostaje oddzielnym kanałem, nie wliczać go jako poprawnego alertu personalizowanego. Dane z CASAS i dokładność etykiet tożsamości wymagają sprawdzenia praw i niezależności gospodarstw; nie zakładać, że anonimowe etykiety ścieżek są tożsamością. T01 PARTIAL, brak decyzji GO i aktywacji; T02 dopiero po odbiorze.

E4.0 (PR #89, E3-89-02): ujednolicono estymand pokrycia akceptacją, pokrycie poprawne i ryzyko warunkowe oraz ograniczono hipotezę wobec progu estymowanego posterioru. Próg prawdziwego posterioru jest oraklem, a wymuszona atrybucja referencją pełnego pokrycia. T01 PARTIAL; kwalifikacja danych i precyzja przed zamrożeniem.

## T01: kwalifikacja wkładu i danych (2026-12-14)

Baza: [exact SHA 92ac0687fb837130c5a729d1232c115d4d6f265f](https://github.com/MatPomGit/arc-ai/tree/92ac0687fb837130c5a729d1232c115d4d6f265f). P10 optymalizuje zestaw czujników dla rozróżnienia klas ADL; POLICY-P01 estymuje zmianę straty przy transferze progu kosztowego. P11 przy ustalonej infrastrukturze i warunkach obserwacji estymuje błędne personalizacje na kwalifikowane zdarzenie przy porównywalnym pokryciu. Odrębność uzasadniona. Crandall i Cook (2009), sMRT oraz [Franc, Prusa i Voracek (2023)](https://www.jmlr.org/papers/v24/21-0048.html) ustanawiają wcześniejsze metody asocjacji i optymalnej abstencji; nie przypisywać pracy nowości reguły Bayesa ani śledzenia. Wkład warunkowy: jawna identyfikowalność adresata, ryzyko personalizacji przy permutacjach i rozdzielenie kanału ogólnego.

Kwalifikacja wyłącznie na podstawie publicznych metadanych (bez pobrania zdarzeń): [CASAS scripted multi-resident, v1, DOI 10.5281/zenodo.15713378](https://doi.org/10.5281/zenodo.15713378), CC BY 4.0, 26 par/52 uczestników według rekordu Zenodo, jedno stanowisko, plik planu Chinook, czynności indywidualne i wspólne. [Katalog CASAS](https://casas.wsu.edu/datasets/) podaje 40 uczestników i nazwę Kyoto dla historycznego wpisu; nie utożsamiać nazw stanowiska, wersji ani liczebności bez manifestu. Role A/B przypisane w scenariuszu nie są automatycznie tożsamością dostępną metodzie. Dopuszczalność jedynie do pomocniczej walidacji w obrębie stanowiska, po kwalifikacji etykiet, par i zgód. Wspólne czynności bez pojedynczego adresata nie stanowią zdarzeń kwalifikowanych do głównego estymandu; regułę wyłączenia ustalić przed oceną, niezależnie od predykcji. Nie używać tożsamości z etykiet testowych jako kotwic wejściowych. [CASAS free living, DOI 10.5281/zenodo.15708568](https://doi.org/10.5281/zenodo.15708568), CC BY 4.0, liczne domy, nie potwierdzono niezależnych etykiet adresata dla zdarzeń. [sMRT](https://pmc.ncbi.nlm.nih.gov/articles/PMC7423766/) opisuje anotacje asocjacji zdarzeń w dwóch lokalizacjach, ale nie potwierdza niezależnego wzorca prawdy adresata ani licencji tych konkretnych anotacji. Brak kwalifikowanego zbioru do potwierdzającego testu między gospodarstwami.

Rekomendacja metodologiczna GO warunkowe dla autonomicznego benchmarku syntetycznego z rozłącznymi układami i niezależnym generatorem prawdy; NO-GO dla twierdzeń o generalizacji empirycznej bez dodatkowego kwalifikowanego materiału. Nie zmieniać statusu deferred ani uruchamiać badania. T01 pozostaje PARTIAL do przeglądu exact HEAD i rozstrzygnięcia warunków GO; przed zamrożeniem określić precyzję na poziomie niezależnego układu, pokrycie minimalne i tolerancję. Brak danych, benchmarku i zgód; pełny audit-live i kompilacja NOT_RUN.

E4.0 (PR #97, E3-97-01–03; baza recenzji b6e5f19e410ac14594beef26a8f6b8e94374d981): formalizacja zbioru idealnego i estymowanego, wspólne wejścia i abstencja przy pustym/wieloelementowym zbiorze; sparowany makro-estymand po niezależnych układach, proponowana precyzja i procedura liczebności; bibliografia 7 pozycji i rozbieżność Kyoto/Chinook. Definicje w main.tex i study.yaml. Brak benchmarku, aktywacji i zamrożenia. T01 PARTIAL do walidacji E5.0; T02 pozostaje warunkowe.

## E6.0: odbiór zakresu T01 (2026-12-14)

Odrębność od P10 i POLICY-P01: PASS, rekomendacja metodologiczna GO wyłącznie dla przyszłego benchmarku syntetycznego, bez generalizacji empirycznej. Dowody: [PR #97](https://github.com/MatPomGit/arc-ai/pull/97), recenzje E3/E5/E6 (6335339334, 6335411468, 6335435249), [HEAD po naprawie regresji](https://github.com/MatPomGit/arc-ai/tree/a3e0c605c0b0204d2222dc9395fb377932335f60). Definicja estymandu w study.yaml i main.tex zgodna po poprawce. CI poprzedniego HEAD: 299/300 testów, błąd synchronizacji definicji, naprawiony bez modyfikacji testu. [CI naprawionego HEAD](https://github.com/MatPomGit/arc-ai/actions/runs/49342340842): w chwili odbioru struktura, metadane, budżety i granica Pages PASS; pełny wynik i kompilacja niepotwierdzone. Decyzja właściciela o aktywacji IDEA/HOLD nie została udokumentowana, zatem nie deklarować T01 GO ani nie zmieniać deferred. T02–T07 odroczone zgodnie z zależnościami; brak benchmarku i zamrożenia protokołu. Pozostaje integracja zakresu koncepcyjnego po pozytywnych bramkach exact HEAD; nie jest to ukończenie badań.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; nierozróżnialność mieszkańców, rozłączne konfiguracje, błędne adresowanie względem alertu ogólnego. Publikacja pozostaje odroczona; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

## T01: decyzja właściciela (2026-12-23)

Właściciel w rozmowie AutoCzat autoryzował aktywację badań po przedstawieniu zakresu benchmarku syntetycznego. GO dotyczy wyłącznie syntetycznych historii i niezależnych układów; nie obejmuje danych empirycznych, publikacji, wdrożeń ani wydatków. Odrębność rozstrzygnięta wcześniej. PR #97 scalony 2026-12-14, merge SHA `0a5fa1f213adad959c44a82193dd6293cf467db6`, zweryfikowany przez GitHub. Baza bieżącej decyzji `d06fff21acc2cf2ac5791a7230d26b54a30652d2`. T01 COMPLETED merytorycznie; T02 READY. Protokół nadal niezamrożony, benchmark NOT_RUN. Aktualizacja katalogu i synchronizacja dokumentów aktywacji wymagają sprawdzenia kontraktu rejestru; nie deklarować ukończenia badań.
