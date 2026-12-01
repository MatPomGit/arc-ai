# Roadmap: MSC-SYNC-P03: Wiek telemetrii ROS 2

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [aparatura #18](https://github.com/MatPomGit/arc-ai/issues/18) tylko dla ewentualnych wspólnych kontraktów czasu. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od SYNC-P01/P02/P04 i AGENT-P01. | brak | NOT_RUN |
| T02 | Uzgodnić definicję wieku, progi i orakl stanu; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować replay ROS 2 z testami opóźnień i kolejności zdarzeń. | T02 | BLOCKED |
| T04 | Sprawdzić zegary, jednostki i kontrprzykłady; raport. | T03 | BLOCKED |
| T05 | Wykonać zamrożone scenariusze HRI w symulacji; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Rozdzielić błędy wieku i modelu, ograniczyć wnioski do symulacji; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
