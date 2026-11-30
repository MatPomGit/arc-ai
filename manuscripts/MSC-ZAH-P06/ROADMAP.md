# Roadmap: MSC-ZAH-P06: Predykcja społecznej niesamowitości

Wersja 0.1.1, 2026-11-30. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. [Issue #7](https://github.com/MatPomGit/arc-ai/issues/7) jest kanonicznym zadaniem: status, zakres i dowody aktualizować tam; poniższe T01–T07 to kolejność odbioru, nie dodatkowe zadania do kolejki.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Wykonać audyt nowości i legalności danych w ramach [#7](https://github.com/MatPomGit/arc-ai/issues/7). | brak | #7 |
| T02 | Uzgodnić protokół i odrębność od ZAH-P02–P04 zgodnie z #7. | T01 GO | #7 |
| T03 | Przygotować testy rozłączności grup i komparatory z #7. | T02 | #7 |
| T04 | Sprawdzić wykonalność niezależnej walidacji i jakość ocen; raport. | T03 | #7 |
| T05 | Wykonać zatwierdzoną ewaluację zgodnie z #7; manifest. | T04 GO i wymagane zgody | #7 |
| T06 | Ocenić generalizację, kalibrację i ograniczenia zgodnie z #7; raport. | T05 | #7 |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | #7 |

Następne zadanie: sprawdzić #7 i wybrać pierwszy niespełniony warunek odbioru. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
