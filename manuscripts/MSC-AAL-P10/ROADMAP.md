# Roadmap: MSC-AAL-P10: Minimalny identyfikowalny zestaw sensorów

Wersja 0.1.0, 2026-11-30. Status planu: PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit). Źródła: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Przed wykonaniem sprawdzić aktualne Issues i PR; nie tworzyć równoległej kolejki.

| ID | Zadanie | Kryterium odbioru i wymagany dowód | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości i wykonalności: Rozróżnić obserwowalność czynności od klasyfikacji anomalii P03 i atrybucji P11. | results/evidence-audit.md: źródła pierwotne, luka i decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Uzgodnienie i zamrożenie protokołu: Zdefiniować minimalną liczność zbioru przy ograniczeniach czułości i FAR oraz udziale nierozróżnialnych stanów po pojedynczej awarii. | study.md i study.yaml: spójne definicje, estymand, komparator, jednostka, progi, reguły braków i zgody | T01 GO | BLOCKED |
| T03 | Minimalny pipeline i testy: Zbudować macierz obserwacji i klasy równoważności, komparatory pełny zestaw, losowy i zachłanny dobór; małe instancje sprawdzić wyczerpująco. | analysis/ i tests/: manifest wersji, deterministyczne fixture i log testów | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja precyzji: Sprawdzić kontrprzykłady nierozróżnialności i wykonalność przeszukiwania. | results/feasibility.md: precyzja, kryteria akceptacji i decyzja GO/NO-GO | T03 | BLOCKED |
| T05 | Zatwierdzona ewaluacja: Ocenić rozłączne układy i wszystkie pojedyncze awarie w zamrożonym modelu. | results/manifest.json: SHA, wersje, seedy/podziały, log QC i odstępstwa | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza i odporność: Raportować minimalną liczność lub granice optimum, niepewność i przypadki braku rozwiązania. | analysis/ i results/: odtwarzalne skrypty Python, przedziały, tabele, wykresy i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i decyzja publikacyjna: Zredagować wyłącznie zweryfikowane wyniki i ograniczenia; sprawdzić nowość, APA 7 lub wymagania czasopisma i gotowość zgłoszeniową. | main.tex: zgodność twierdzeń z dowodami, bibliografia, kompilacja, decyzja właściciela | T06 | BLOCKED |

## Bramki

NO-GO jeśli wkład redukuje się do zwykłego feature selection; gwarancje ograniczyć do jawnych założeń. Wszystkie parametry są propozycjami do uzgodnienia z kanonicznym protokołem. Nie aktywować IDEA/HOLD bez zgody właściciela. Zero-spend; dane ograniczone i osobowe poza Git. Pomiary, zgłoszenie i publikacja wymagają odrębnych zgód.

## Następne zadanie

T01: zweryfikować istniejące dowody, Issues i PR; przejść do pierwszego nieukończonego zadania dopiero po spełnieniu zależności. Stany początkowe nie są oceną dotychczasowych osiągnięć. Dowód ukończenia: nieudokumentowany; przy odbiorze zapisać aktualny SHA, odnośnik do dowodu i decyzję. E0–E8 stosować w ramach każdego zadania, nie jako substytut metodologii.
