# Roadmap: MSC-SYNC-P03: Wiek telemetrii ROS 2

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [aparatura #18](https://github.com/MatPomGit/arc-ai/issues/18) tylko dla ewentualnych wspólnych kontraktów czasu. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od SYNC-P01/P02/P04 i AGENT-P01. | brak | PARTIAL |
| T02 | Uzgodnić definicję wieku, progi i orakl stanu; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować replay ROS 2 z testami opóźnień i kolejności zdarzeń. | T02 | BLOCKED |
| T04 | Sprawdzić zegary, jednostki i kontrprzykłady; raport. | T03 | BLOCKED |
| T05 | Wykonać zamrożone scenariusze HRI w symulacji; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Rozdzielić błędy wieku i modelu, ograniczyć wnioski do symulacji; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 1c022c4b8eeddb7a94528d7368b767e3c99ca094. Wybrano prostą bramkę maksymalnego wieku obserwacji (Age of Information) i niezależny orakl stanu. Główny wynik: błędne dopuszczenia na wszystkie okazje decyzyjne, przy minimalnym pokryciu poprawnym wykonaniem. Oddzielono stare, lecz nadal poprawne dane od błędu. Brak sterowania robotem. Punkt odniesienia: Related AGENT-P01 and SYNC-P01/P02; full AoI and HRI literature review pending.. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja referencji i literatura; T02 dopiero po GO.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; zamrożone scenariusze HRI, rozdzielenie błędu wieku od błędu modelu, tylko symulacyjne wnioski. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

## T01 — rozbudowa analityczna (2026-12-23, PARTIAL)
Zweryfikowano rozróżnienie AoI i AoII w pełnych tekstach Yates i in. (2021, sekcja I) oraz Maatouk i in. (2020, sekcje I–II). [Manuskrypt](main.tex) oddziela błędne dopuszczenia od pokrycia poprawnych; [diagnostyka](analysis/age_identity.py) oraz [raport](results/age_identity.json) dokumentują 60 komórek i 300 dokładnych kontroli analitycznych. To nie benchmark HRI, nie GO i nie zamrożenie protokołu. Następne pozostaje T01: audyt prac HRI i odbiór odrębności, następnie ewentualny T02.
