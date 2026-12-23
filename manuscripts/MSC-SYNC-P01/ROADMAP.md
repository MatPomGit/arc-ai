# Roadmap: MSC-SYNC-P01 — Dryf zegarów smartfonu i EEG a dokładność czasowych miar samoregulacji

Status planu: PROPOSED; nie zmienia statusu naukowego. Źródło: [study.md](study.md). ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości, wykonalności i pokrewnych prac dla MSC-SYNC-P01 | Macierz źródeł, luka, decyzja GO/NO-GO | brak | PARTIAL |
| T02 | Porównać modele offsetu i dryfu zegara; wygenerować replay ze znanym dryfem i zmierzyć błąd metryk regulacji względem referencji. | Zapisany estymand, komparator, jednostka analizy, miara główna i plan niepewności | T01 GO | BLOCKED |
| T03 | Zweryfikować dostępność narzędzi, danych, licencji i wymaganych zgód z protokołu; przygotować minimalny reprodukowalny pipeline | Manifest wersji, test syntetyczny lub uzasadnienie braku potrzeby | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja kontrastu T02, ocena wykonalności i precyzji | Raport z kryteriami GO/NO-GO, bez traktowania symulacji jako danych empirycznych | T03 | BLOCKED |
| T05 | Wykonać zatwierdzony protokół z kontrolą jakości | Manifest danych i log wykonania albo jawna blokada | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza główna, niepewność i wrażliwość dla kontrastu T02 | Odtwarzalny skrypt Python, wyniki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: T01 (najpierw sprawdzić istniejące dowody i aktualne Issues). Wszystkie stany początkowe są niezweryfikowane; nie oznaczają cofnięcia wcześniejszego postępu. Publikacja i pomiary wymagają odrębnych zgód.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 1c022c4b8eeddb7a94528d7368b767e3c99ca094. Wybrano korektę afiniczną zegara wobec stałego offsetu, główny wynik: bezwzględny błąd syntetycznego czasu recovery. Offset znika w różnicy tego samego zegara, ale dryf pozostaje. Python potwierdził 6 ms błędu przy 100 ppm i 60 s oraz poprawność korekty afinicznej. Brak danych EEG i pomiarów człowieka. Punkt odniesienia: Lamport (1978), logical versus physical ordering, https://doi.org/10.1145/359545.359563. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja referencji i literatura; T02 dopiero po GO.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; odtwarzalne porównanie map zegarów oraz wpływu na estymowane metryki, symulacja nie jest danymi sprzętowymi. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
