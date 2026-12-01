# Roadmap: MSC-SYNC-P02 — Niepewność opóźnienia kamery Android w synchronizacji spojrzenia ze zdarzeniami gry 2D

Status planu: PROPOSED; nie zmienia statusu naukowego. Źródło: [study.md](study.md). ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości, wykonalności i pokrewnych prac dla MSC-SYNC-P02 | Macierz źródeł, luka, decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Rozdzielić opóźnienie akwizycji, renderowania i timestampów; kalibrować opóźnienie kamery względem niezależnego zdarzenia referencyjnego. | Zapisany estymand, komparator, jednostka analizy, miara główna i plan niepewności | T01 GO | BLOCKED |
| T03 | Zweryfikować dostępność narzędzi, danych, licencji i wymaganych zgód z protokołu; przygotować minimalny reprodukowalny pipeline | Manifest wersji, test syntetyczny lub uzasadnienie braku potrzeby | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja kontrastu T02, ocena wykonalności i precyzji | Raport z kryteriami GO/NO-GO, bez traktowania symulacji jako danych empirycznych | T03 | BLOCKED |
| T05 | Wykonać zatwierdzony protokół z kontrolą jakości | Manifest danych i log wykonania albo jawna blokada | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza główna, niepewność i wrażliwość dla kontrastu T02 | Odtwarzalny skrypt Python, wyniki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: T01 (najpierw sprawdzić istniejące dowody i aktualne Issues). Wszystkie stany początkowe są niezweryfikowane; nie oznaczają cofnięcia wcześniejszego postępu. Publikacja i pomiary wymagają odrębnych zgód.
