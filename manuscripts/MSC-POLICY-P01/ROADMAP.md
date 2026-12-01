# Roadmap: MSC-POLICY-P01: Kosztowa abstencja

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od AAL-P04/P11 i metod selektywnej predykcji. | brak | NOT_RUN |
| T02 | Uzgodnić porównywalność kosztów i kryterium transferu; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować adaptery trzech domen i rozłączną kalibrację; testy. | T02 | BLOCKED |
| T04 | Sprawdzić stabilność decyzji przy zmianie kosztów; raport. | T03 | BLOCKED |
| T05 | Ocenić domeny niewidziane w kalibracji; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić wrażliwość na koszty i granice transferu; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
