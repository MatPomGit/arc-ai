# Roadmap: MSC-AGENT-P01: Proweniencja decyzji

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć nowość względem TOCTOU, transakcji i SYNC-P03. | brak | PARTIAL |
| T02 | Uzgodnić definicję nieaktualnej przesłanki i orakla; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować adapter replay współbieżności i testy restartów; bez fizycznego wdrożenia. | T02 | BLOCKED |
| T04 | Sprawdzić kontrprzykłady i równoważność semantyki komparatorów; raport. | T03 | BLOCKED |
| T05 | Uruchomić zamrożone rodziny zdarzeń; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić narzut, błędy detekcji i granice założeń przyczynowych; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 75c158ba7ceb295286144bc74fb063cdcc350c5d. Wybrano atomowe sprawdzenie wersji zasobów wraz z wykonaniem, epokę restartu i niezależny orakl zmian stanu. Wynik główny: niewykryte zatwierdzenia nieaktualnych przesłanek na wszystkie okazje decyzyjne, przy minimalnym pokryciu poprawnym wykonaniem. Komparator transakcyjny obowiązkowy; odrębność od wieku telemetrii SYNC-P03. Punkt odniesienia: Lamport (1978), https://doi.org/10.1145/359545.359563. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.
