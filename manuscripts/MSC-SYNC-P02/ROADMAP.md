# Roadmap: MSC-SYNC-P02 — Niepewność opóźnienia kamery Android w synchronizacji spojrzenia ze zdarzeniami gry 2D

Status planu: PROPOSED; nie zmienia statusu naukowego. Źródło: [study.md](study.md). ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości, wykonalności i pokrewnych prac dla MSC-SYNC-P02 | Macierz źródeł, luka, decyzja GO/NO-GO | brak | PARTIAL |
| T02 | Rozdzielić opóźnienie akwizycji, renderowania i timestampów; kalibrować opóźnienie kamery względem niezależnego zdarzenia referencyjnego. | Zapisany estymand, komparator, jednostka analizy, miara główna i plan niepewności | T01 GO | BLOCKED |
| T03 | Zweryfikować dostępność narzędzi, danych, licencji i wymaganych zgód z protokołu; przygotować minimalny reprodukowalny pipeline | Manifest wersji, test syntetyczny lub uzasadnienie braku potrzeby | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja kontrastu T02, ocena wykonalności i precyzji | Raport z kryteriami GO/NO-GO, bez traktowania symulacji jako danych empirycznych | T03 | BLOCKED |
| T05 | Wykonać zatwierdzony protokół z kontrolą jakości | Manifest danych i log wykonania albo jawna blokada | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza główna, niepewność i wrażliwość dla kontrastu T02 | Odtwarzalny skrypt Python, wyniki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: T01 (najpierw sprawdzić istniejące dowody i aktualne Issues). Wszystkie stany początkowe są niezweryfikowane; nie oznaczają cofnięcia wcześniejszego postępu. Publikacja i pomiary wymagają odrębnych zgód.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 1c022c4b8eeddb7a94528d7368b767e3c99ca094. Wybrano kalibrację mediany opóźnienia i kwantyli reszt wobec stałego offsetu. Oddzielono ekspozycję, odczyt, callback, inferencję i wyświetlenie. Główny wynik: MAE wyrównania względem niezależnej referencji, pokrycie przedziału pomocniczo. Bez referencji optycznej tylko symulacja, bez twierdzeń o dokładności spojrzenia. Punkt odniesienia: Android Camera2 CaptureResult SENSOR_TIMESTAMP, https://developer.android.com/reference/android/hardware/camera2/CaptureResult.html. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja referencji i literatura; T02 dopiero po GO.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; osobne pomiary latencji rzeczywistej kamery, niepewność dopasowania czasowego i ograniczenia. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

## T01 — doprecyzowanie modelu (2026-12-23, PARTIAL)

Model median warunkowych, 36 dokładnych konfiguracji rozkładu liczników i diagnostyka przesunięcia rozkładu w `analysis/median_diagnostic.py` oraz `analysis/median_diagnostic.csv`. Odrębność od SYNC-P01: estymand opóźnienia warunkowego, nie dryfu. Brak danych fizycznych i GO, T02–T07 bez zmiany. Zweryfikowano dokumentację Camera2 SENSOR_TIMESTAMP oraz Krafka i in. (2016), pełny tekst, s. 2176–2184.
