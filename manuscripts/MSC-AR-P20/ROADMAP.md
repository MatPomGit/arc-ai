# Roadmap: MSC-AR-P20: Kontrfaktyczna ocena polityk XR

Wersja 0.1.0, 2026-11-30. Status planu: PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit). Źródła: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Przed wykonaniem sprawdzić aktualne Issues i PR; nie tworzyć równoległej kolejki.

| ID | Zadanie | Kryterium odbioru i wymagany dowód | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości i wykonalności: Audyt off-policy evaluation; rozstrzygnąć granicę wobec POLICY-P02, który bada braki zależne od interwencji. | results/evidence-audit.md: źródła pierwotne, luka i decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Uzgodnienie i zamrożenie protokołu: Zamrozić wartość alternatywnej polityki, horyzont, decyzje, propensities i warunki identyfikacji; główny kontrast przy pełnej obserwacji zgodnie z study.md. | study.md i study.yaml: spójne definicje, estymand, komparator, jednostka, progi, reguły braków i zgody | T01 GO | BLOCKED |
| T03 | Minimalny pipeline i testy: Zbudować syntetyczny replay z prawdą wartości; porównać direct method, IPS i doubly robust. | analysis/ i tests/: manifest wersji, deterministyczne fixture i log testów | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja precyzji: Sprawdzić positivity, efektywną liczebność, oracle i pokrycie przedziałów; niepełne logi tylko w odrębnej analizie wrażliwości po uzgodnieniu main.tex. | results/feasibility.md: precyzja, kryteria akceptacji i decyzja GO/NO-GO | T03 | BLOCKED |
| T05 | Zatwierdzona ewaluacja: Wykonać benchmark rozłącznych trajektorii i polityk o kontrolowanym overlap. | results/manifest.json: SHA, wersje, seedy/podziały, log QC i odstępstwa | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza i odporność: Oszacować bias i pokrycie, wariancję wag oraz wrażliwość na naruszenia założeń. | analysis/ i results/: odtwarzalne skrypty Python, przedziały, tabele, wykresy i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i decyzja publikacyjna: Zredagować wyłącznie zweryfikowane wyniki i ograniczenia; sprawdzić nowość, APA 7 lub wymagania czasopisma i gotowość zgłoszeniową. | main.tex: zgodność twierdzeń z dowodami, bibliografia, kompilacja, decyzja właściciela | T06 | BLOCKED |

## Bramki

NO-GO przy braku identyfikacji; przed aktywacją rozstrzygnąć rozbieżność study.md i main.tex. Wszystkie parametry są propozycjami do uzgodnienia z kanonicznym protokołem. Nie aktywować IDEA/HOLD bez zgody właściciela. Zero-spend; dane ograniczone i osobowe poza Git. Pomiary, zgłoszenie i publikacja wymagają odrębnych zgód.

## Następne zadanie

T01: zweryfikować istniejące dowody, Issues i PR; przejść do pierwszego nieukończonego zadania dopiero po spełnieniu zależności. Stany początkowe nie są oceną dotychczasowych osiągnięć. Dowód ukończenia: nieudokumentowany; przy odbiorze zapisać aktualny SHA, odnośnik do dowodu i decyzję. E0–E8 stosować w ramach każdego zadania, nie jako substytut metodologii.
