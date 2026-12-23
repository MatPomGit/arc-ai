# Roadmap: MSC-AAL-P05: Uczenie rutyn ADL

Wersja 0.1.5, 2026-12-14. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P03 i POLICY-P02. | brak | GO (decyzja właściciela 2026-12-14) |
| T02 | Uzgodnić rozdzielenie dryfu, awarii i zapominania; protokół. | T01 GO | NOT_RUN (gotowe do prac metodologicznych) |
| T03 | Przygotować chronologiczny replay z kontrolą budżetu etykiet; testy. | T02 | BLOCKED |
| T04 | Sprawdzić generator dryfu i brak dostępu do przyszłych etykiet; raport. | T03 | BLOCKED |
| T05 | Wykonać zamrożoną ewaluację chronologiczną; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić wrażliwość na błędną detekcję dryfu i zapominanie; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T02 (opracowanie protokołu syntetycznego, bez uruchamiania badania). Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 03f1862a31e4dba9857a7e381e555a918085cb85. Wybrano chronologiczne test-before-train, regresję logistyczną i ograniczony bufor replay. Wynik główny: błąd zbalansowany po zmianie rutyny przy równym budżecie etykiet; zapominanie kontrolowane odrębnym progiem. Awarię czujnika i rzeczywisty dryf generować niezależnie. Punkt odniesienia: Gama et al. (2014), https://researchportal.ip-paris.fr/en/publications/a-survey-on-concept-drift-adaptation/ Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.


## Odbiór częściowy T01 (2026-12-14)

Baza: 92ac0687fb837130c5a729d1232c115d4d6f265f. Kryterium odrębności od P03 i POLICY-P02 rozstrzygnięto pozytywnie dla ograniczonego wkładu porównawczego; porównano literaturę Gama (2014), Chua (2022), Hiremath i Plötz (2024). Dowód: [study.md](study.md), [main.tex](main.tex), [references.bib](references.bib) w tym samym zapisie. Wstępna kwalifikacja CASAS: DOI 10.5281/zenodo.15708568, CC BY 4.0 według NLM; kompletność i niezależność etykiet zmian/awarii niepotwierdzone. Nie pobierano danych. Preferowana jest ścieżka wyłącznie syntetyczna po właściwej zgodzie; nie wymaga ona empirycznej kwalifikacji CASAS, ale nie jest zatwierdzonym eksperymentem. T01 pozostaje PARTIAL ze względu na brak potwierdzonej ścieżki realizacji i GO dla aktywacji. T02 i dalsze zadania odroczone zgodnie z zależnościami; nie zmieniono concept/deferred.

## E3: spójność i wykonalność konstrukcyjna (2026-12-14)

Baza `4baf29daeba5bfda5eada4a39c84758de20cc2ae`, [CI PASS bazy](https://github.com/MatPomGit/arc-ai/actions/runs/49337448027). Ujednolicono opis, formalny plan i manuskrypt: wyłącznie proponowana ścieżka syntetyczna, rzeczywiste dane poza bieżącym zakresem. Analityczny przykład rozdzielnych mechanizmów w [study.md](study.md#wykonalność-konstrukcyjna-ścieżki-syntetycznej) potwierdza warunkową wykonalność konstrukcyjną, nie kwalifikację generatora. T01 PARTIAL do decyzji GO; T02 nie rozpoczęto. Nie pobierano danych, nie uruchamiano benchmarku, nie zmieniono statusu. CI nowego HEAD wymaga potwierdzenia.

## Decyzja właściciela T01 (2026-12-14)

Właściciel naukowy wydał decyzję GO dla warunkowej ścieżki całkowicie syntetycznej i kontynuacji metodologicznej MSC-AAL-P05 w rozmowie dotyczącej PR #94 (polecenie „Daję go”). Podstawa: [exact HEAD przed zapisem](https://github.com/MatPomGit/arc-ai/commit/45906776d00f854dbf445dbf0019766dae870571), [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49370048948), analiza wykonalności w study.md. T01 GO; T02 dopuszczalne. Nie oznacza zamrożenia protokołu, kwalifikacji generatora, aktywacji benchmarku, zgody na dane rzeczywiste, publikację ani zmianę statusu concept/deferred. Wspólne wymagania pozostają obowiązujące.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; rozdzielona ewaluacja chronologiczna, generator dryfu bez przyszłych etykiet, wrażliwość na detekcję i zapominanie. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
