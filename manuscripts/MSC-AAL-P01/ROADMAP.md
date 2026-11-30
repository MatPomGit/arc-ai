# Roadmap: MSC-AAL-P01: Odporna na awarie architektura Edge AI

Wersja 0.1.0, 2026-11-30. Status planu: PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit). Źródła: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Historyczny [PR #16](https://github.com/MatPomGit/arc-ai/pull/16).

| ID | Zadanie | Kryterium odbioru i wymagany dowód | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości i wykonalności: Porównać local-first z trwałym buforowaniem i cloud-first z równoważną semantyką oraz kontraktem ujawniania danych; odnieść się do PR #16 i gałęzi metodologicznej przed zamrożeniem protokołu. | results/evidence-audit.md: źródła pierwotne, luka i decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Uzgodnienie i zamrożenie protokołu: Ustalić różnicę średniej frakcji zdarzeń nieuzgodnionych w oknie czasowym na niezależny sparowany scenariusz; czas odzyskania jako wynik wtórny. | study.md i study.yaml: spójne definicje, estymand, komparator, jednostka, progi, reguły braków i zgody | T01 GO | BLOCKED |
| T03 | Minimalny pipeline i testy: Zbudować syntetyczne ślady, wstrzykiwanie awarii, niezależny orakl i audyt egress; testować duplikaty, odrzucenia i restart. | analysis/ i tests/: manifest wersji, deterministyczne fixture i log testów | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja precyzji: Sprawdzić proponowane 20 par rozwojowych i symulacyjnie precyzję, pokrycie oraz zerową wariancję; 200 par to robocze minimum, nie wynik obliczenia mocy. | results/feasibility.md: precyzja, kryteria akceptacji i decyzja GO/NO-GO | T03 | BLOCKED |
| T05 | Zatwierdzona ewaluacja: Uruchomić zamrożone pary z rozłącznymi seedami i rodzinami awarii; zachować nieudane przebiegi. | results/manifest.json: SHA, wersje, seedy/podziały, log QC i odstępstwa | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza i odporność: Bootstrap na poziomie scenariusza, kontrola wielokrotności H2, cenzorowanie czasu; wykluczyć przewagę przy naruszeniu kontraktu. | analysis/ i results/: odtwarzalne skrypty Python, przedziały, tabele, wykresy i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i decyzja publikacyjna: Zredagować wyłącznie zweryfikowane wyniki i ograniczenia; sprawdzić nowość, APA 7 lub wymagania czasopisma i gotowość zgłoszeniową. | main.tex: zgodność twierdzeń z dowodami, bibliografia, kompilacja, decyzja właściciela | T06 | BLOCKED |

## Bramki

NO-GO przy nierównoważnym komparatorze, nieudokumentowanej nowości lub braku możliwości spełnienia wspólnych ograniczeń. Wszystkie parametry są propozycjami do uzgodnienia z kanonicznym protokołem. Nie aktywować IDEA/HOLD bez zgody właściciela. Zero-spend; dane ograniczone i osobowe poza Git. Pomiary, zgłoszenie i publikacja wymagają odrębnych zgód.

## Następne zadanie

T01: zweryfikować istniejące dowody, Issues i PR; przejść do pierwszego nieukończonego zadania dopiero po spełnieniu zależności. Stany początkowe nie są oceną dotychczasowych osiągnięć. Dowód ukończenia: nieudokumentowany; przy odbiorze zapisać aktualny SHA, odnośnik do dowodu i decyzję. E0–E8 stosować w ramach każdego zadania, nie jako substytut metodologii.
