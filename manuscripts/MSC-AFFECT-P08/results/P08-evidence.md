# P08-M0: kwalifikacja dowodów i wykonalności

Data: 2026-12-14. Baza audytu: `e4ef6b4528ab83d08100f9d5265f6a76259ed114`. Właściciel naukowy: Mateusz Pomianek. Status: PARTIAL, brak zgody na eksperyment i brak potwierdzonego węzła. Jest to kierunkowy przegląd źródeł, nie przegląd systematyczny ani wynik eksperymentu.

## Literatura 2022–2026

Wyszukiwanie 2026-12-14: hasła „deadline-aware edge inference scheduling”, „real-time multimodal inference scheduling”, „data-aware model selection”, „stream processing edge SLO”, „EDF goodput GPU inference”. Zakres: mechanizmy planowania, przeciążenia, jakości wejścia i terminowości; odrzucano jako bezpośrednie porównania prace bez związku z harmonogramowaniem. Poziom odczytu jawny w tabeli.

| Źródło | Zweryfikowany zakres | Konsekwencja dla P08 |
|---|---|---|
| [Kalmia, INFOCOM 2022](https://ieeexplore.ieee.org/document/9796661/) (abstrakt) | Predykcja czasu wykonania, harmonogramowanie DNN na heterogenicznych serwerach, przepustowość i naruszenia terminów. | Sama redukcja liczby spóźnień nie jest nowością. |
| [Jellyfish, RTSS 2022](https://research.vu.nl/en/publications/jellyfish-timely-inference-serving-for-dynamic-edge-networks/) i [Nigade i in., Real-Time Systems 2024](https://doi.org/10.1007/s11241-024-09418-4) (abstrakt i tekst HTML) | Adaptacja danych i modelu, miękkie SLO opóźnienia end-to-end przy zmiennej sieci. | Jednowęzłowy replay P08 nie testuje tej samej klasy problemu; nie porównywać liczb między publikacjami. Oba teksty to jedna linia badań. |
| [Beaver, CCGrid 2024](https://ieeexplore.ieee.org/abstract/document/10701355) (abstrakt) | Dopasowanie zasobów do topologii przetwarzania strumieni na rozproszonych węzłach. | Nie przypisywać nowości samemu zarządzaniu kolejką lub rozmieszczeniu usług. |
| [Dynamic Batching and Early-Exiting, VTC 2024](https://scholars.cityu.edu.hk/en/publications/dynamic-batching-and-early-exiting-for-accurate-and-timely-edge-i/) (abstrakt) | Dynamiczny dobór batch i głębokości inferencji. | W głównym porównaniu P08 koszt modelu i ścieżka wykonania powinny być jednakowe. |
| [Sedlak i in., 2025](https://doi.org/10.1007/s12530-025-09753-2) (tekst HTML, sekcje 1, 4–6) | Adaptacja lokalnej konfiguracji strumieni do SLO, ewaluacja na Jetson Orin z trzema usługami. | P08 nie powinien twierdzić, że lokalna adaptacja SLO jest nowa. |
| [Multimodal Remote Inference, MASS 2025](https://ieeexplore.ieee.org/abstract/document/11206222) (indeksowany abstrakt, pełny tekst niedostępny) | Harmonogramowanie dwóch modalności, błąd inferencji jako funkcja wektora Age of Information. | Świeżość multimodalna jest znanym problemem; P08 nie mierzy błędu afektu. |
| [SneakPeek, SoCC 2025](https://doi.org/10.1145/3772052.3772217), [preprint](https://arxiv.org/abs/2505.06641) (metadane, abstrakt) | Selekcja modelu i harmonogramowanie zależne od danych. | Jakość wejścia nie uzasadnia samodzielnie deklaracji nowości. |
| [Rate-Assured GPU Inference for 5G AI Slices, SIGCOMM 2026](https://scholar.nycu.edu.tw/en/publications/rate-assured-gpu-inference-for-5g-ai-slices/) (indeksowany abstrakt, pełny tekst niedostępny) | Hierarchical Token Bucket i EDF; goodput jako tempo terminowych ukończeń klasy. | EDF i goodput mają bezpośrednie współczesne precedensy. P08 stosuje inną normalizację: odsetek prób, nie tempo. |
| [O'Connor, 2026](https://doi.org/10.54097/r75exk30) (abstrakt i metadane wydawcy; jakość metodologiczna niezweryfikowana) | EDF i przewidywane ukończenie w symulacji audio-wideo. | Bezpośrednie ostrzeżenie przed twierdzeniem o nowości EDF dla multimodalności; nie traktować jako zweryfikowanego wzorca wydajności. |

Kalmia i Rate-Assured stanowią silne precedensy pojęciowe, nie gotowe równoważne implementacje dla lokalnego replay. Nie wykazano jeszcze przewagi nad współczesnym systemem ani wyczerpującego pokrycia literatury. Minimalny uzasadniony wkład to replikacja/rozszerzenie eksperymentalne: określenie warunków, w których kontrolowany EDF poprawia albo pogarsza terminowy valid-output goodput przy zanikach, opóźnieniach, duplikacji i degradacji strumienia. Nie deklarować nowego algorytmu.

## Audyt istniejącej implementacji

Na bazie audytu dostępne są [kod](../../../research/affective/src/arc_affective/p08_benchmark.py), [testy](../../../research/affective/tests/test_p08_benchmark.py) oraz [historyczny raport](../../../research/affective/reports/P08-data-qa.md). Kod blob `e4332fc69fdc34331cfbfbb0683355b8606e0337`; testy blob `1e1ace85775c457b4b927d7983d19dc516584903`. Historyczny PASS zgłoszono w issue #45 dla arc-affective commit `05cfb258512911fe3064a82a51198835c52596c0`; nie jest to nowy PASS na bazie audytu.

Odczyt statyczny: implementacja jest wirtualna, używa zadanych czasów obsługi i sześciu scenariuszy, z kontrolą zachowania liczby rekordów i deterministyczności. Nie należy jej kopiować do manuskryptu. W obecnym kodzie tylko deadline_quality odrzuca złą jakość przed kolejką, korzysta z dokładnego wirtualnego czasu zakończenia aktywnego zadania, selekcjonuje według jakości i nie usuwa przeterminowanych pozycji przed dispatch. Wszyscy mają deadline 100 ms, zatem porządek EDF jest w zasadzie porządkiem przyjścia; nie można wyizolować efektu priorytetu deadline. Zbiór seen rośnie wraz z czasem replay, więc limit kolejki nie jest dowodem ograniczonej pamięci całego systemu. Testy nie wykazują równoważności reguł ważności lub realnej latencji. Nie uruchomiono ponownie testów w tym przebiegu.

Decyzja dla kolejnego dopuszczalnego etapu: zachować kod historyczny jako punkt odniesienia; zastosować identyczne reguły ważności, usuwania przeterminowanych, limitu i odrzucania na wejściu w bounded FIFO i bounded EDF; jedyna różnica główna to kolejność dispatch. Użyć różnych, z góry określonych deadline modalności, aby EDF mógł faktycznie zmieniać kolejność; kontrola negatywna ze wspólnym deadline powinna dać zgodną kolejność (przy identycznych tie-break). Wykluczyć oracle przyszłego czasu obsługi. Oddzielić ablation usuwania przeterminowanych i fallback od kontrastu głównego. Duplikaty liczyć w mianowniku prób; brakujące zdarzenia przed ingress rejestrować odrębnie jako brak pokrycia oczekiwanego harmonogramu. Ograniczyć pamięć deduplikacji jawnie określonym horyzontem/limitem. Wymaga freeze M1, nie jest jeszcze wdrożeniem.

## Macierz wykonalności sprzętu

| Kandydat ze study.md/source_plan.md | Potwierdzony stan | Decyzja |
|---|---|---|
| Istniejąca stacja robocza CPU | Kandydat, model CPU/OS/Python na węźle UNAVAILABLE | Pierwszy wybór po kwalifikacji i autoryzacji; brak GPU jako wymogu. |
| Raspberry Pi 5 | Kandydat, RAM/OS/Python/tryb zasilania UNAVAILABLE | Replikacja opcjonalna; żadnego zakupu. |
| GPU | Dostępność i wersje runtime UNAVAILABLE | Nie jest potrzebny do bazowego replay; fallback oddzielnie. |

Właściwe źródło kontraktów sprzętu wskazuje [docs/equipment.md](../../../docs/equipment.md). Nie kopiowano prywatnych identyfikatorów, hostów ani konfiguracji sieci. Dostęp do węzła, jego stan, zgoda na uruchomienie pomiarów i rzeczywiste wersje nie są potwierdzone. Wymagany minimalny manifest po właściwej zgodzie: model CPU, RAM, OS/kernel, Python, monotonic clock i jego rozdzielczość, plan zasilania, obciążenie tła, wersja kodu, seed, konfiguracja i checksum śladu. N=0, syntetyczne metadane, brak akwizycji sensorów, brak płatnych usług.

## Bramka

G0–G4: brak pełnego odbioru; brak freeze protokołu, kwalifikacji realnego węzła, pomiarów, oceny niepewności i porównania końcowego. M0 pozostaje PARTIAL; kwalifikacja sprzętowa i mocniejszy odczyt najbliższych metod nadal wymagane. Nie zamrażać M1, nie wykonywać eksperymentu ani nie zmieniać statusu naukowego.

## Uzupełnienie M0: bezpośrednie porównania (2026-12-14)

Odczyt pełnego tekstu HTML trzech przypiętych wersji preprintów, bez ponawiania poprzedniej kwerendy. Dane i wyniki poniżej opisują cudze badania, nie P08.

| Źródło i fragment | Nowy dowód metodologiczny | Ograniczenie porównywalności |
|---|---|---|
| Wolfrath, Frink i Chandra, [SneakPeek, arXiv:2505.06641v1](https://arxiv.org/html/2505.06641v1), V, VI-A, VI-D | Porównanie MaxAcc-EDF i LO-EDF z priorytetami oraz grupowaniem; model selection, batching i estymacja trafności zależna od danych. Trzy zastosowania, RTX 3060; analiza wrażliwości na rozkład deadline i intensywność żądań. | EDF jest rzeczywistym komparatorem w literaturze, ale zmienny model i batching zmieniają przestrzeń decyzji. Nie przenosić ich utility na goodput P08. |
| Zhang, Sun i Ji, [Multimodal Remote Inference, arXiv:2508.07555v2](https://arxiv.org/html/2508.07555v2), III–V | Polityka progowa oparta na indeksie AoI, optymalna dla zdefiniowanego dwumodalnego problemu transmisji; numeryczne studium predykcji stanu robota (Bipedal Walker), porównania RR/random. | Minimalizacja błędu predykcji zależnego od wspólnej świeżości modalności nie jest maksymalizacją odsetka terminowo obsłużonych pakietów. P08 nie ma modelu błędu predykcji. Nie deklarować przewagi nad polityką AoI ani jakości fuzji. |
| Cao i in., [EdgeServing, arXiv:2605.05527v1](https://arxiv.org/html/2605.05527v1), V–VI (preprint z 2026-05-07) | Jedno GPU, dobór modelu, punktu early-exit i batch; rzeczywisty zegar, trzy platformy, wejścia Poissona, kalibracja SLO; ablacja Early-Exit+EDF i komparator Symphony. | Aktualny bliski precedens dla deadline-aware edge serving. Inne zasoby, klasy zadań i możliwość adaptacji kosztu/accuracy; P08 nie ma równoważnej przestrzeni decyzji. |

Wniosek: bounded EDF jest metodą referencyjną, nie nowym algorytmem. Utrzymać główny kontrast EDF–FIFO przy identycznym torze wykonania i regułach przyjęcia. Nie nazywać FIFO współczesnym SOTA. Porównanie z nowszymi systemami jest jakościowe, bez zestawiania ich liczb z P08. Wkład dotyczy warunkowej odporności lokalnej kolejki przy kontrolowanych błędach dostarczania i niejednorodnych terminach, a nie jakości multimodalnej inferencji. W przypadku późniejszego dopuszczalnego rozszerzenia komparator oparty na przewidywanym slack może korzystać wyłącznie z kosztu oszacowanego przed testem; nie jest to dodatkowy obowiązkowy benchmark ani zamrożona decyzja M1. Raportować goodput per modality obok agregatu, aby ujawnić głodzenie źródeł; osobno odsetek braków względem oczekiwanych emisji. Wymaga to zachowania tej samej definicji próby i kryterium ważności między politykami.

Kwalifikacja sprzętu: wskazane w dokumentacji ścieżki kontraktów aparatury nie były dostępne pod oczekiwanymi lokalizacjami. Dostępny opis procedury inwentaryzacji w uprawnionym źródle nie zawiera potwierdzonego pomiaru węzła dla P08. Nie jest dowodem gotowości hosta ani uprawnienia do jego uruchomienia. Szczegóły prywatnej infrastruktury pozostają poza publicznym ARC. Stan rzeczywistego manifestu i dostępności: UNAVAILABLE. Nie uruchomiono probe, benchmarku ani akwizycji. M0 pozostaje PARTIAL; kwalifikacja fizycznego węzła i właściwa autoryzacja są warunkami dalszych badań.

## E3: konstrukcyjna kontrola kontrastu EDF–FIFO (2026-12-14)

Baza `5ef70409cb668c851209c9039a6ef508e3fe7fcb`, [CI PASS bazy](https://github.com/MatPomGit/arc-ai/actions/runs/49354704069). Poniższe dwa ręcznie wyprowadzone przykłady to dowody możliwości, nie wyniki replay, testy wykonane na sprzęcie ani oszacowania efektu. W chwili t=5 ms wszystkie wymienione zadania już oczekują w kolejce w podanej kolejności FIFO; serwer jest wolny, pojemność co najmniej trzy, brak nowych przyjść, wszystkie zadania są ważne, brak preempcji. D oznacza termin bezwzględny, C zadany koszt obsługi. Za terminowe przyjęto ukończenie nie później niż D.

| Przykład | Kolejka (zadanie: D, C w ms) | FIFO: ukończenie lub odrzucenie | EDF: ukończenie lub odrzucenie | Terminowe ważne wyniki wśród tych prób |
|---|---|---|---|---|
| EDF korzystny | A: 12, 4; B: 8, 2 | A=9; B wygasłe przed dispatch | B=7; A=11 | FIFO 1/2, EDF 2/2 |
| EDF niekorzystny | A: 10, 2; B: 10, 2; C: 9, 4 | A=7; B=9; C wygasłe przed dispatch lub ukończone po terminie, zależnie od reguły granicznej | C=9; A=11 (spóźnione); B wygasłe przed dispatch | FIFO 2/3, EDF 1/3 |

Przykłady rozstrzygają, że znak kontrastu nie jest zagwarantowany przez EDF i zależy od obciążenia oraz rozkładu terminów i kosztów. Dla kontroli negatywnej jednakowy względny deadline daje porządek FIFO tylko wtedy, gdy termin jest wyznaczany od tego samego monotonicznego czasu przyjęcia, a remisy, przyjęcie, odrzucanie i usuwanie przeterminowanych są identyczne. Przy terminach pochodzących z czasu źródłowego i przestawieniu kolejności dostarczania warunek może nie zachodzić.

Do rozstrzygnięcia w M1 po spełnieniu zależności: jeden wspólny punkt początkowy opóźnienia, semantyka granicy deadline (ukończenie <= D; osobno reguła dispatch dla t=D), identyczne widoczne metadane dla obu polityk i brak dostępu do przyszłego kosztu. Rozdzielić rozpoznawalną przy przyjęciu nieważność od późniejszej oceny ważności wyniku; tylko ta pierwsza może stanowić filtr wejścia. Każdej próbie ingress przypisać jeden rozłączny wynik końcowy (w tym duplikat, odrzucenie, wygaśnięcie, wynik nieważny, ważny spóźniony lub ważny terminowy), a brak emisji przed ingress liczyć osobno. Ustalić hierarchię kategorii przed freeze, aby uniknąć podwójnego liczenia. To wymagania do protokołu, nie jego zamrożenie. Nie zmieniono kodu ani zakresu badań. Issues #18, #20, #21 pozostają otwarte; dostępność i kwalifikacja fizycznego węzła UNAVAILABLE. M0 PARTIAL.
