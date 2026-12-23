# Roadmap: MSC-POLICY-P01: Kosztowa abstencja

Wersja 0.1.4, 2026-12-14. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od AAL-P04/P11 i metod selektywnej predykcji. | brak | GO (projekt protokołu) |
| T02 | Uzgodnić porównywalność kosztów i kryterium transferu; protokół. | T01 GO | PARTIAL (E2) |
| T03 | Przygotować adaptery trzech domen i rozłączną kalibrację; testy. | T02 | BLOCKED |
| T04 | Sprawdzić stabilność decyzji przy zmianie kosztów; raport. | T03 | BLOCKED |
| T05 | Ocenić domeny niewidziane w kalibracji; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić wrażliwość na koszty i granice transferu; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: odbiór protokołu T02; bez aktywacji badań. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 693cb961b3085732322d0394dde3b2e932b47f50. Wybrano analityczną decyzję Bayesa zamiast dodatkowego uczenia polityki: próg 1−C_R/C_E. Główny wynik to różnica znormalizowanej straty wobec stałego progu, przy jawnych kosztach i rozłącznych domenach kalibracji. Kontrola Python: 4/4 przypadki dla progu 0,8; brak benchmarku transferu. Punkt odniesienia: El-Yaniv and Wiener (2010), selective classification and risk-coverage; https://jmlr.org/papers/v11/el-yaniv10a.html. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.

## Rozstrzygnięcie T01 (2026-12-14): GO dla projektu protokołu, nie aktywacji badań

Baza `e4ef6b4528ab83d08100f9d5265f6a76259ed114`. Uzupełnienie wcześniejszego przeglądu, nie powtórzenie testu progu. Porównano aktualne study.md AAL-P04 i AAL-P11 na tej samej bazie.

| Źródło | Wspólny element | Granica wkładu P01 |
| --- | --- | --- |
| [Chow (1970)](https://doi.org/10.1109/TIT.1970.1054406) | Optymalna reguła błędu i odrzucenia | Próg kosztowy jest znany, nie stanowi nowego algorytmu. |
| [Franc, Prusa i Voracek (2023)](https://www.jmlr.org/papers/v24/21-0048.html) | Bayesowska selekcja; równoważność strategii dla różnych modeli odrzucenia | Nie przypisywać nowości samemu łączeniu ryzyka, pokrycia i kosztów. |
| [Ovadia i in. (2019)](https://proceedings.neurips.cc/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html) | Degradacja niepewności i kalibracji przy zmianie rozkładu | Kalibracja źródłowa nie gwarantuje kalibracji docelowej. |
| [Kamath, Jia i Liang (2020)](https://aclanthology.org/2020.acl-main.503/) | Selektywne odpowiadanie i kalibrator uczony poza domeną testową | Transfer kalibratora nie jest nowy. P01 dotyczy jawnego rozdzielenia zmiany kosztu i zmiany prawdopodobieństwa poprawności. |
| AAL-P04 | Bezpieczeństwo semantyczne w Smart Home przy porównywalnym poprawnym pokryciu | P01 nie bada bramki polityki ani gwarancji bezpieczeństwa. |
| AAL-P11 | Nierozróżnialne stany i błędna atrybucja mieszkańca przy porównywalnej akceptacji | P01 nie estymuje tożsamości ani granic identyfikowalności. |

Przegląd ukierunkowany na oficjalne rekordy i abstrakty, nie systematyczny. Wkład porównawczy: kiedy dostosowanie progu do znanego kosztu domeny poprawia stratę wobec stałego progu i kiedy przesunięcie kalibracji niweluje tę korzyść. Bez twierdzenia o nowości Bayesowskiej reguły lub uniwersalnej przewadze.

**Rozstrzygnięcie analityczne.** Niech q będzie docelowym warunkowym prawdopodobieństwem poprawności, p estymacją źródłową, r=C_R/C_E, tau=1-r. Dla kosztu poprawnego działania 0 oraz błędnego C_E>0 (0<=r<=1), po normalizacji C_E=1, warunkowa strata wynosi 1-q dla działania i r dla abstencji. Nadwyżka nad oraklem to |q-tau| razy wskaźnik niezgodności decyzji (z ustaloną abstencją przy remisie); w tym także zero przy q=tau. Na zbiorze niezgodnych decyzji |q-tau|<=|p-q|, więc oczekiwany regret <= E|p-q|. To granica błędu posterioru, nie ECE; źródłowa kalibracja nie kontroluje tej wielkości w domenie docelowej. Przykład konstrukcyjny, nie wynik eksperymentu: r=0,2, p=0,85, q=0,65; działanie daje stratę 0,35 zamiast 0,2, regret 0,15. Zmiana samego kosztu przy niezmienionym q może być obsłużona bez ponownego uczenia; zmiana q wymaga oddzielnej analizy. Przykład potwierdza możliwość porażki, nie częstość.

**Ścieżka danych:** wybrać wyłącznie autorskie, prospektywne scenariusze syntetyczne, bez rekordów uczestników, modeli płatnych, danych biometrycznych, sterowania fizycznego ani kopiowania cudzych korpusów. Jednostka to niezależna rodzina scenariusza; obserwowalny wynik binarny oznacza poprawność proponowanej akcji według odrębnej prawdy symulacyjnej. XR: wybór celu interfejsu; AAL: poprawność intencji akcji (nie jej gwarantowane bezpieczeństwo); HRI: trafność proponowanej akcji symulowanego robota. Trzy domeny nie mogą być wyłącznie zmianą nazw: w T02 zdefiniować odrębne mechanizmy generowania wyniku i score oraz kontrolowane przesunięcia; oddzielić zmianę kosztu od zmiany kalibracji. Wspólne zdarzenie binarne i jawne koszty umożliwiają porównanie matematyczne, nie równoważność realnych szkód. Nie wykazano jeszcze gotowości generatora, praw do ewentualnych zewnętrznych zasobów ani zgody na uruchomienie. Brak danych empirycznych i benchmarku; nie są konieczne do projektu syntetycznego. W T02 udokumentować pochodzenie generatora, izolację etykiet orakla, licencję własnego kodu, manifest, warunki wykluczenia scenariusza i bramki #20/#21; przed T05 wymagana właściwa zgoda. Dane empiryczne poza wybraną ścieżką.

Decyzja T01: GO metodologiczne do T02, bez zmiany concept/deferred, bez zamrożenia protokołu, bez aktywacji ani zgody na badania. Odrębność i wykonalność projektu syntetycznego rozstrzygnięte; gotowość danych i wykonanie pozostają NOT_RUN. Następne T02: ustalić porównywalność kosztów i kryterium transferu.

## T02 / E2 (2026-12-14)

Baza 3f4a215bbb86b8ee51672215a302c9cdb1421ccc, PR #107. Wdrożono propozycję protokołu w study.md, study.yaml i main.tex v0.1.2: trzy jawnie syntetyczne mechanizmy score, koszt i posterior shift rozdzielone czynnikowo, wspólny kalibrator, uczciwy stały próg, orakl, sparowana strata oczekiwana i warunkowy przedział Hoeffdinga. Uzupełniono pięć rekordów literatury na podstawie oficjalnych rekordów wydawców. H2 jako raportowanie wtórne, nie hipoteza testowana. T02 wymaga E3 (spójność, matematyka, kompilacja, CI); T03 po odbiorze. Bez wyników, bez zamrożenia i bez aktywacji.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; stabilność przy zmianie kosztów i niewidziane domeny, granice transferu i pełne mianowniki. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
