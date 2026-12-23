# Roadmap: MSC-POLICY-P02: Braki pomiaru zależne od interwencji

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć identyfikowalność MNAR i odrębność od AR-P20. | brak | PARTIAL |
| T02 | Uzgodnić graf zależności decyzji i braków; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować generator z latentną prawdą i testy mechanizmów braków. | T02 | BLOCKED |
| T04 | Sprawdzić przypadki nieidentyfikowalne i positivity; raport. | T03 | BLOCKED |
| T05 | Wykonać zamrożone symulacje na niezależnych seedach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić pokrycie, szerokość granic i wrażliwość na założenia; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 693cb961b3085732322d0394dde3b2e932b47f50. Wybrano częściową identyfikację przy MNAR: przedział [L,L+M] dla wyniku [0,1] przy spełnionych warunkach identyfikacji leczenia. IPW wyłącznie warunkowo przy MAR i positivity. Główny wynik: pokrycie prawdziwej wartości przedziałem z niepewnością próbkowania; szerokość pomocniczo. Python: cztery uzupełnienia dają granice 0,25 i 0,75. Punkt odniesienia: Manski, partial identification with missing data, https://www.sciencedirect.com/science/article/pii/S0888613X04001124. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; niezależne seedy, nieidentyfikowalność, pokrycie i szerokość granic oraz wrażliwość na założenia. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

## Dalszy dowód częściowy T01 (2026-12-23)

[Diagnostyka rozkładu](results/finite_sample_bounds.csv), [kod](analysis/finite_sample_bounds.py) i [manuskrypt](main.tex): 18/18 kontroli, dowód konserwatywnego pokrycia całego zbioru identyfikacji. Nie zmieniono bramek, T02 nadal BLOCKED; konieczny odbiór źródeł i metodologii przez właściciela.
