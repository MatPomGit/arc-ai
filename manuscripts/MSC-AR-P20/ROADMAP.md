# Roadmap: MSC-AR-P20: Kontrfaktyczna ocena XR

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od POLICY-P02 i rozbieżność zakresu study.md/main.tex. | brak | PARTIAL |
| T02 | Uzgodnić warunki identyfikacji i zakres obserwacji; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować replay z niezależną prawdą wartości polityki; testy. | T02 | BLOCKED |
| T04 | Sprawdzić positivity i stabilność wag; raport. | T03 | BLOCKED |
| T05 | Ocenić rozłączne trajektorie i polityki; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Zweryfikować obciążenie i pokrycie przy naruszeniach założeń; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 75c158ba7ceb295286144bc74fb063cdcc350c5d. Rozstrzygnięto rozbieżność study.md/main.tex: główny benchmark pełnych logów z kontrolowaną propensją, braki egzogeniczne tylko jako wrażliwość. MNAR wywołane interwencją należy do POLICY-P02. Wybrano DM, IPS i DR na prostym jednodecyzyjnym modelu, RMSE wartości polityki względem prawdy symulacyjnej; brak overlap oznacza brak identyfikacji. Punkt odniesienia: Dudik et al. (2011), https://www.microsoft.com/en-us/research/publication/doubly-robust-policy-evaluation-and-learning-2/. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.
