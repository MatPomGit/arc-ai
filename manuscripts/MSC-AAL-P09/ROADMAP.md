# Roadmap: MSC-AAL-P09: Prywatność i użyteczność

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P01/P03 i wiarygodność modelu zagrożeń. | brak | NOT_RUN |
| T02 | Uzgodnić regułę oceny frontu kompromisu; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować adaptery agregacji i niezależny model rekonstrukcji; testy. | T02 | BLOCKED |
| T04 | Sprawdzić siłę komparatora i rozłączność gospodarstw; raport. | T03 | BLOCKED |
| T05 | Ocenić zamrożone poziomy agregacji na legalnych śladach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić niepewność frontu i wrażliwość na model rekonstrukcji; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
