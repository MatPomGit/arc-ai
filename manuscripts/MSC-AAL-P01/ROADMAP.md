# Roadmap: MSC-AAL-P01: Odporność Edge AI

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od offline-first i uzgodnić niezintegrowaną rewizję metodologiczną z protokołem; sprawdzić [PR #16](https://github.com/MatPomGit/arc-ai/pull/16). | brak | NOT_RUN |
| T02 | Uzgodnić definicję utraty zdarzeń i wspólny kontrakt architektur; zatwierdzony protokół. | T01 GO | BLOCKED |
| T03 | Przygotować orakl efektów i adapter awarii; test odrzucenia, duplikacji i restartu. | T02 | BLOCKED |
| T04 | Zweryfikować precyzję przy zerowej wariancji i niezależności scenariuszy; raport symulacji. | T03 | BLOCKED |
| T05 | Wykonać sparowane przebiegi awarii i zachować nieudane realizacje; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Zweryfikować wnioskowanie przy naruszeniach kontraktu i cenzorowaniu odzyskania; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
