# Roadmap: MSC-ZAH-P06: Predykcja społecznej niesamowitości

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. Niniejsza roadmapa jest kanonicznym planem i rejestrem statusów oraz dowodów; issues tylko dla konkretnych blokad, usterek i wspólnych zależności. Zakres: porównać Appearance × Motion × Context z A-only, B-only, |A−B| i A×B, ocenić kalibrację i generalizację na niewidzianych obserwatorach i animacjach, zachować rozłączność tożsamości awatara, osoby źródłowej i scenariusza; dane zależne od przyszłych eksperymentów ARC Neuro i ich legalnego pozyskania. Nie zastępować tej pracy analizą opisową P02–P04, nie trenować na nieuprawnionych nagraniach ani traktować diagnozy jako parametru nienaturalności.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Wykonać audyt nowości i legalności danych. | brak | NOT_VERIFIED |
| T02 | Uzgodnić protokół i odrębność od ZAH-P02–P04 zgodnie z protokołem. | T01 GO | NOT_VERIFIED |
| T03 | Przygotować testy rozłączności grup i komparatory z #7. | T02 | NOT_VERIFIED |
| T04 | Sprawdzić wykonalność niezależnej walidacji i jakość ocen; raport. | T03 | NOT_VERIFIED |
| T05 | Wykonać zatwierdzoną ewaluację zgodnie z protokołem; manifest. | T04 GO i wymagane zgody | NOT_VERIFIED |
| T06 | Ocenić generalizację, kalibrację i ograniczenia zgodnie z protokołem; raport. | T05 | NOT_VERIFIED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | NOT_VERIFIED |

Następne zadanie: zweryfikować dostępne dowody i wybrać pierwszy niespełniony warunek odbioru. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.
