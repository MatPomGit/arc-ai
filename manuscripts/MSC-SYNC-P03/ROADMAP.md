# Roadmap: MSC-SYNC-P03: Wiek telemetrii ROS 2 a decyzje bezpieczeństwa

Wersja 0.1.0, 2026-11-30. Status planu: PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit). Źródła: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Przed wykonaniem sprawdzić aktualne Issues i PR; nie tworzyć równoległej kolejki.

| ID | Zadanie | Kryterium odbioru i wymagany dowód | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości i wykonalności: Oddzielić data age od błędu synchronizacji i TOCTOU; porównać z SYNC-P01/P02/P04 i AGENT-P01. | results/evidence-audit.md: źródła pierwotne, luka i decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Uzgodnienie i zamrożenie protokołu: Ustalić odsetek błędnych decyzji na nieaktualnej obserwacji, mianownik wszystkich kwalifikowanych decyzji oraz wtórny rozkład wieku. | study.md i study.yaml: spójne definicje, estymand, komparator, jednostka, progi, reguły braków i zgody | T01 GO | BLOCKED |
| T03 | Minimalny pipeline i testy: Zbudować deterministyczny symulator ROS 2 lub replay zgodny z ROS 2, niezależny orakl stanu i wstrzykiwanie opóźnień, kolejek i reorder. | analysis/ i tests/: manifest wersji, deterministyczne fixture i log testów | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja precyzji: Sprawdzić zegary, jednostki, definicję wieku, progi i kontrprzykłady; odróżnić opóźnienie od błędu timestamp. | results/feasibility.md: precyzja, kryteria akceptacji i decyzja GO/NO-GO | T03 | BLOCKED |
| T05 | Zatwierdzona ewaluacja: Wykonać zamrożony benchmark rozłącznych scenariuszy HRI z wariantem referencyjnym bez opóźnień. | results/manifest.json: SHA, wersje, seedy/podziały, log QC i odstępstwa | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza i odporność: Raportować sparowane różnice, p95/p99 wieku i niepewność scenariuszową; rozdzielić błędy wieku i modelu. | analysis/ i results/: odtwarzalne skrypty Python, przedziały, tabele, wykresy i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i decyzja publikacyjna: Zredagować wyłącznie zweryfikowane wyniki i ograniczenia; sprawdzić nowość, APA 7 lub wymagania czasopisma i gotowość zgłoszeniową. | main.tex: zgodność twierdzeń z dowodami, bibliografia, kompilacja, decyzja właściciela | T06 | BLOCKED |

## Bramki

NO-GO gdy nie można ustalić niezależnego stanu referencyjnego; brak twierdzeń o fizycznym bezpieczeństwie. Wszystkie parametry są propozycjami do uzgodnienia z kanonicznym protokołem. Nie aktywować IDEA/HOLD bez zgody właściciela. Zero-spend; dane ograniczone i osobowe poza Git. Pomiary, zgłoszenie i publikacja wymagają odrębnych zgód.

## Następne zadanie

T01: zweryfikować istniejące dowody, Issues i PR; przejść do pierwszego nieukończonego zadania dopiero po spełnieniu zależności. Stany początkowe nie są oceną dotychczasowych osiągnięć. Dowód ukończenia: nieudokumentowany; przy odbiorze zapisać aktualny SHA, odnośnik do dowodu i decyzję. E0–E8 stosować w ramach każdego zadania, nie jako substytut metodologii.
