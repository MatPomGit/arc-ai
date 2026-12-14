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
