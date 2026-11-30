# Roadmap: MSC-POLICY-P01: Kosztowo kalibrowana abstencja

Wersja 0.1.0, 2026-11-30. Status planu: PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit). Źródła: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Przed wykonaniem sprawdzić aktualne Issues i PR; nie tworzyć równoległej kolejki.

| ID | Zadanie | Kryterium odbioru i wymagany dowód | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości i wykonalności: Audyt selective prediction i decision theory; odrębność od AAL-P04, AAL-P11 i XR. | results/evidence-audit.md: źródła pierwotne, luka i decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Uzgodnienie i zamrożenie protokołu: Zamrozić macierze kosztów i główny kontrast oczekiwanej straty przy określonym pokryciu, niezależnie dla XR, AAL i HRI. | study.md i study.yaml: spójne definicje, estymand, komparator, jednostka, progi, reguły braków i zgody | T01 GO | BLOCKED |
| T03 | Minimalny pipeline i testy: Zbudować trzy syntetyczne rodziny zadań, kalibrację na osobnym zbiorze, komparatory bez abstencji, stały próg i próg kosztowy. | analysis/ i tests/: manifest wersji, deterministyczne fixture i log testów | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja precyzji: Sprawdzić skale kosztów, dostępność wsparcia i stabilność kalibracji; nie dostrajać kosztów na wynikach. | results/feasibility.md: precyzja, kryteria akceptacji i decyzja GO/NO-GO | T03 | BLOCKED |
| T05 | Zatwierdzona ewaluacja: Wykonać walidację held-out domen i zmian kosztów na zamrożonych scenariuszach. | results/manifest.json: SHA, wersje, seedy/podziały, log QC i odstępstwa | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza i odporność: Raportować krzywe strata-pokrycie, kalibrację, różnice domenowe i wrażliwość na koszty. | analysis/ i results/: odtwarzalne skrypty Python, przedziały, tabele, wykresy i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i decyzja publikacyjna: Zredagować wyłącznie zweryfikowane wyniki i ograniczenia; sprawdzić nowość, APA 7 lub wymagania czasopisma i gotowość zgłoszeniową. | main.tex: zgodność twierdzeń z dowodami, bibliografia, kompilacja, decyzja właściciela | T06 | BLOCKED |

## Bramki

NO-GO bez odrębnego wkładu transferowego; nie interpretować symulacji jako bezpieczeństwa robota. Wszystkie parametry są propozycjami do uzgodnienia z kanonicznym protokołem. Nie aktywować IDEA/HOLD bez zgody właściciela. Zero-spend; dane ograniczone i osobowe poza Git. Pomiary, zgłoszenie i publikacja wymagają odrębnych zgód.

## Następne zadanie

T01: zweryfikować istniejące dowody, Issues i PR; przejść do pierwszego nieukończonego zadania dopiero po spełnieniu zależności. Stany początkowe nie są oceną dotychczasowych osiągnięć. Dowód ukończenia: nieudokumentowany; przy odbiorze zapisać aktualny SHA, odnośnik do dowodu i decyzję. E0–E8 stosować w ramach każdego zadania, nie jako substytut metodologii.
