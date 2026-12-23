# Roadmap: MSC-ZAH-P06: Predykcja społecznej niesamowitości

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. Niniejsza roadmapa jest kanonicznym planem i rejestrem statusów oraz dowodów; issues tylko dla konkretnych blokad, usterek i wspólnych zależności. Zakres: porównać Appearance × Motion × Context z A-only, B-only, |A−B| i A×B, ocenić kalibrację i generalizację na niewidzianych obserwatorach i animacjach, zachować rozłączność tożsamości awatara, osoby źródłowej i scenariusza; dane zależne od przyszłych eksperymentów ARC Neuro i ich legalnego pozyskania. Nie zastępować tej pracy analizą opisową P02–P04, nie trenować na nieuprawnionych nagraniach ani traktować diagnozy jako parametru nienaturalności.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Wykonać audyt nowości i legalności danych. | brak | PARTIAL |
| T02 | Uzgodnić protokół i odrębność od ZAH-P02–P04 zgodnie z protokołem. | T01 GO | NOT_VERIFIED |
| T03 | Przygotować testy rozłączności grup i komparatory z #7. | T02 | NOT_VERIFIED |
| T04 | Sprawdzić wykonalność niezależnej walidacji i jakość ocen; raport. | T03 | NOT_VERIFIED |
| T05 | Wykonać zatwierdzoną ewaluację zgodnie z protokołem; manifest. | T04 GO i wymagane zgody | NOT_VERIFIED |
| T06 | Ocenić generalizację, kalibrację i ograniczenia zgodnie z protokołem; raport. | T05 | NOT_VERIFIED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | NOT_VERIFIED |

Następne zadanie: zweryfikować dostępne dowody i wybrać pierwszy niespełniony warunek odbioru. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 693cb961b3085732322d0394dde3b2e932b47f50. Zachowano RMSE, wybrano ridge z jawnie zdefiniowanymi interakcjami i komparatorem appearance-only. Cechy percepcyjne nie mogą pochodzić z tych samych ocen testowego obserwatora bez jawnej dostępności predykcyjnej. Podział przez niezależne bloki źródło–awatar–klip–scenariusz; jedna składowa oznacza brak możliwości pełnej walidacji. Dane wyłącznie z zatwierdzonych ZAH-P02–P04. Punkt odniesienia: Existing ZAH-P06 design and related ZAH-P02–P04; full literature/rights gate pending.. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; niezależna walidacja i jakość ocen, generalizacja i kalibracja bez nadinterpretacji psychologicznej. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
