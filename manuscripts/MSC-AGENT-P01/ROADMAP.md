# Roadmap: MSC-AGENT-P01: Proweniencja decyzji

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć nowość względem TOCTOU, transakcji i SYNC-P03. | brak | NOT_RUN |
| T02 | Uzgodnić definicję nieaktualnej przesłanki i orakla; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować adapter replay współbieżności i testy restartów; bez fizycznego wdrożenia. | T02 | BLOCKED |
| T04 | Sprawdzić kontrprzykłady i równoważność semantyki komparatorów; raport. | T03 | BLOCKED |
| T05 | Uruchomić zamrożone rodziny zdarzeń; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić narzut, błędy detekcji i granice założeń przyczynowych; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
