# Roadmap: MSC-AR-P19: Międzykulturowy transfer afektu

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć równoważność konstruktu i dostęp do danych obu domen. | brak | NOT_RUN |
| T02 | Uzgodnić harmonizację etykiet i kierunki transferu; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować adapter danych i kontrolę rozłączności osób; testy. | T02 | BLOCKED |
| T04 | Sprawdzić pokrycie klas i porównywalność bodźców; raport. | T03 | BLOCKED |
| T05 | Wykonać zatwierdzoną walidację zewnętrzną bez dostrajania na testach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić wrażliwość na język i bodźce, bez przypisywania różnic wyłącznie kulturze; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
