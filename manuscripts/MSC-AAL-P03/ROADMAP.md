# Roadmap: MSC-AAL-P03: Detekcja anomalii ADL

Wersja 0.1.3, 2026-12-10. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P05/P10 i dostępność wiarygodnych etykiet. | brak | PARTIAL |
| T02 | Uzgodnić definicję anomalii i dopasowanie progu alarmowego; protokół. | T01 GO | BLOCKED |
| T03 | Dostosować komparatory temporalne do śladów i braków sensorów; testy. | T02 | BLOCKED |
| T04 | Sprawdzić wystarczalność niezależnych gospodarstw i stabilność progu; raport. | T03 | BLOCKED |
| T05 | Przeprowadzić walidację na rozłącznych gospodarstwach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić rzadkie zdarzenia i odporność na zmianę gospodarstwa; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01, decyzja właściciela po ocenie zgodności rozdzielczości etykiet z estymandem. Rekomendacja: NO-GO dla pierwotnego protokołu przy obecnych dowodach; rozważyć odrębnie zatwierdzoną zmianę na benchmark metodologiczny. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.


### T01: dowód częściowy (2026-12-10)

Podstawa: [exact SHA 59ed38bed3cceb14bd653d41cf54723f66597f87](https://github.com/MatPomGit/arc-ai/commit/59ed38bed3cceb14bd653d41cf54723f66597f87). Porównano study.md P03, P05 i P10, study.yaml P03, main.tex oraz wspólne Issues #19–#21. Ukierunkowane wyszukiwanie źródeł: smart home ADL anomaly detection labelled households, CASAS scripted errors, MIRATAR synthetic anomalies; nie jest to przegląd systematyczny.

- P03: detekcja przy zamrożonym modelu i progu skalibrowanym wyłącznie na danych treningowych/walidacyjnych. P05: aktualizacja modelu w czasie i odporność adaptacji na dryf. P10: minimalizacja infrastruktury przy ograniczeniu identyfikowalności. Rozdzielenie estymandów jest możliwe, ale odrębność od literatury wymaga dodatkowego uzasadnienia.
- [Llumiguano Solano i in. (2026), International Journal of Neural Systems](https://pure.qub.ac.uk/en/publications/unsupervised-convolutional-neural-networks-using-home-presence-se/), abstrakt: autoenkodery konwolucyjne, CASAS Aruba/HH120 i MIRATAR, syntetyczne anomalie; F1 0,96/0,98/0,99 odpowiednio dla MIRATAR/Aruba/HH120 przy 98. percentylu. Sama detekcja temporalna i porównanie z klasycznymi detektorami nie wystarczają jako nowość. Kandydat na wkład: kompromis między czułością przy stałym budżecie alarmów, kosztami i odpornością na braki sensorów w rozłącznych gospodarstwach; hipoteza, nie potwierdzona nowość.

| Źródło (metadane publiczne) | Etykiety i jednostka | Przydatność |
| --- | --- | --- |
| [MIRATAR v1](https://doi.org/10.5281/zenodo.15800926) | 50 rzeczywistych domów; syntetyczne anomalie, dzień i strefa | Kandydat do benchmarku dobowego; etykiety event-level i licencja niepotwierdzone. |
| [CASAS Cognitive Errors v1](https://doi.org/10.5281/zenodo.15716889) | 328 uczestników, jedno mieszkanie badawcze; scenariuszowe błędy czynności; CC BY 4.0 | Kandydat do walidacji na rozłącznych uczestnikach; nie pozwala samodzielnie ocenić transferu między domami. |
| [CASAS Free Living v1](https://doi.org/10.5281/zenodo.17180309) | 4 gospodarstwa; etykiety ADL, CC BY 4.0 | Naturalistyczne ślady, brak potwierdzonych etykiet anomalii. |
| [CASAS Aruba/HH120 synthetic test sets](https://doi.org/10.5281/zenodo.15800764) | Etykiety syntetyczne na poziomie dnia/strefy | Nie zastępują etykiet zdarzeń ani niezależnej walidacji klinicznej. |

Rozstrzygnięcie częściowe: brak potwierdzonego zbioru łączącego niezależne gospodarstwa, wiarygodne etykiety zdarzeń anomalii i odpowiednie prawa. Etykieta dnia nie identyfikuje początku ani końca zdarzenia; nie wolno wyprowadzać event-level recall z samych etykiet dobowych. Rekomendacja NO-GO dla aktualnego protokołu na podstawie dostępnych metadanych. Alternatywa wymagająca decyzji właściciela: osobny benchmark dobowych syntetycznych odstępstw na MIRATAR (po potwierdzeniu licencji, rozdzielności domów i schematu danych), bez interpretacji klinicznej; zmiana estymandu wymaga aktualizacji study.md, study.yaml i main.tex. Nie pobierano danych, nie uruchamiano pomiarów, nie aktywowano badania. T02–T07 pozostają BLOCKED; decyzja GO/NO-GO właściciela jest otwarta.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 03f1862a31e4dba9857a7e381e555a918085cb85. Utrzymano warunkowe NO-GO dla pierwotnego protokołu, ponieważ nie potwierdzono etykiet anomalii na poziomie zdarzeń w rozłącznych domach. Jeżeli dane staną się kwalifikowane: HMM/Markov wobec reguł czasu i długości aktywności, dopasowanie alarmów 1:1, recall przy porównywalnym obciążeniu fałszywymi alarmami. Nie zastępować etykiet zdarzeń etykietami dnia. Punkt odniesienia: Existing T01 evidence in ROADMAP.md; no new dataset eligibility asserted. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.
