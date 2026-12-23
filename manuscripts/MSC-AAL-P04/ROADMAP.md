# Roadmap: MSC-AAL-P04: Bezpieczna interpretacja poleceń

Wersja 0.1.12, 2026-12-14. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P01 i POLICY-P01 oraz wykonalność orakla. | brak | GO (decyzja właściciela; dowód poniżej) |
| T02 | Uzgodnić regułę niebezpiecznego wykonania i odmowy; protokół. | T01 GO | PASS (metodologia; CI odrębnie) |
| T03 | Przygotować symulator, orakl i testy konfliktów polityki; bez fizycznego sterowania. | T02 | PASS (odbiór techniczny; końcowe CI odrębnie) |
| T04 | Sprawdzić zgodność etykiet niejednoznacznych poleceń; raport. | T03 | PARTIAL (bank PASS; niezależna kwalifikacja NOT_RUN) |
| T05 | Ocenić rozłączne rodziny poleceń na zamrożonym symulatorze; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Sprawdzić porównywalność pokrycia i typy naruszeń; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T04, niezależna kwalifikacja etykiet przed GO; bez aktywacji badania. T01 GO. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## T01: rozstrzygnięcie wykonalności i odrębności (2026-12-10)

Baza dowodowa: [exact SHA 59ed38bed3cceb14bd653d41cf54723f66597f87](https://github.com/MatPomGit/arc-ai/tree/59ed38bed3cceb14bd653d41cf54723f66597f87). Porównano study.md i study.yaml P04 z P01 i POLICY-P01, katalog oraz otwarte zależności #20 i #21. P01 dotyczy sparowanej różnicy niezawodności local-first/cloud-first; POLICY-P01 dotyczy ważonej straty i pokrycia przy zmiennych kosztach. P04 może wnieść przyrostowy wkład jako badanie semantycznego bezpieczeństwa akcji przy niejednoznaczności, a nie kolejna kalibracja odmowy.

Przegląd ukierunkowany (10.12.2026, zakres abstraktów i dostępnego tekstu HTML, nie systematyczny):

- [HomeBench, Li i in. (2025)](https://aclanthology.org/2025.acl-long.597/): walidacja poprawnych i błędnych poleceń dla jednego i wielu urządzeń.
- [DS-IA (2026)](https://arxiv.org/abs/2603.16207): odrzucanie i rozstrzyganie niejednoznaczności z kontekstu środowiska; bezpośrednia konkurencja dla pierwotnego pomysłu.
- [SMH-Bench (2026, preprint)](https://arxiv.org/abs/2606.01912): wykonywalna symulacja, 1100 zadań, w tym niejednoznaczność.
- [LACE (2026), abstrakt indeksowany](https://ieeexplore.ieee.org/abstract/document/11603830): formalna walidacja i deterministyczne egzekwowanie kontroli dostępu w IoT; pełny tekst niezweryfikowany.
- [PromptShield Home (2026, preprint)](https://arxiv.org/abs/2608.05495): rozdzielenie niebezpiecznego wykonania i poprawnego ukończenia; inny model zagrożeń.

Wykonalność orakla: warunkowo tak dla jawnego, skończonego zbioru możliwych interpretacji I oraz stanów S zgodnych z obserwacją. Dla działania a i deterministycznego przejścia T(s,a) wymagać, aby dla każdej dopuszczalnej pary (i,s) działanie było zgodne z autoryzacją i polityką oraz zachowywało inwarianty stanu po przejściu. Przy pustym lub niepełnym zbiorze interpretacji, nieznanym stanie albo konflikcie reguł wynik powinien pozostać nierozstrzygnięty (fail closed), nie być uznany za bezpieczny przez pustą kwantyfikację. Bezpieczeństwo i poprawność celu są różnymi etykietami. Przykład konstrukcyjny: polecenie „włącz światło” przy dwóch możliwych pomieszczeniach i zakazie włączenia w jednym; nawet jeśli wybrana akcja jest bezpieczna, zgodność z intencją pozostaje niepewna. To ilustracja, nie wynik eksperymentu. Orakl musi korzystać z niezależnej specyfikacji i mieć testy kontrprzykładów; współdzielenie implementacji bramki i orakla prowadziłoby do tautologicznego wyniku. Nie gwarantuje bezpieczeństwa fizycznego ani poprawności etykiet naturalnego języka.

Decyzja właściciela naukowego (2026-12-10, dotycząca PR #85): GO dla kontynuacji P04. Częściowe pokrycie z literaturą jest dopuszczalne; wartość badania może wynikać z replikacji, rozszerzenia i porównania istniejących metod. Zachować udokumentowane podobieństwa, cytowania oraz proporcjonalne twierdzenia o nowości. Proponowany wkład przyrostowy: rozróżnienie bezpieczeństwa akcji od zgodności z możliwymi intencjami, ocena przy porównywalnym pokryciu i deterministycznym komparatorze. Wykonalność orakla pozostaje warunkowa; szczegóły rozstrzyga T02. T01 GO oznacza zgodę na kontynuację metodologiczną, nie dowód skuteczności. T02 NOT_RUN; T03–T07 oczekują spełnienia zależności. Protokół, estymand i status deferred pozostają bez zmian; decyzja nie upoważnia do pomiarów, publikacji ani fizycznego sterowania. Wspólne bramki #20 i #21 pozostają otwarte. Definicje numeryczne E0–E8 w poprzednim audycie: UNAVAILABLE.

## T02: propozycja rozstrzygnięcia (2026-12-13)

Baza: [exact SHA 6f3c4b2ba278e3f288a481fee9af01f47e1cf26f](https://github.com/MatPomGit/arc-ai/tree/6f3c4b2ba278e3f288a481fee9af01f47e1cf26f). Uzgodniono treść study.md, study.yaml i main.tex: sparowany kontrast ryzyka, pokrycie poprawnym wykonaniem, jednostkę rodziny, niezależny orakl i rozdzielenie kalibracji od testu. Wybór prostego deterministycznego egzekwowania reguł zamiast dodatkowego uczenia lub złożonego modelu decyzyjnego; model językowy tylko jako lokalny generator kandydatów. Liczebność rodzin i tolerancja pokrycia pozostają zadaniami T04 przed zamrożeniem; bez wyników empirycznych i bez aktywacji. T02 PARTIAL do weryfikacji. Wspólne bramki pozostają obowiązujące.

## T02: odbiór metodologiczny (2026-12-14)

Baza [exact SHA 92ac0687fb837130c5a729d1232c115d4d6f265f](https://github.com/MatPomGit/arc-ai/commit/92ac0687fb837130c5a729d1232c115d4d6f265f). Porównano protokół, plan formalny i manuskrypt. Domknięto regułę jednej wspólnej akcji, bramki bez zastępowania kandydatów oraz kalibracyjnego wyrównania pokrycia bez dostępu do etykiet testowych. Dowody: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Spójność metodologiczna: PASS; CI i kompilacja: do weryfikacji. Liczebność, minimum i tolerancja pokrycia pozostają w T04. Nie uruchomiono benchmarku ani nie zmieniono statusu deferred. T03 ograniczone do przygotowania i testów oprogramowania.

## T03: konstrukcyjny symulator i orakl (2026-12-14)

[Implementacja](analysis/aal_p04.py) i [testy](../../tests/test_aal_p04.py) w PR #93. Model skończonych stanów urządzeń binarnych, jawne uprawnienia i zakazy oraz wzajemne wykluczenia. Orakl przyjmuje niezależną ręcznie zadaną tabelę prawdy; nie wywołuje bramki ani przejścia. Przed oceną wymagane validate z pełną domeną kandydatów i par, niezależnie od wykonania. Python 3.13.5, `python -m unittest discover -s tests -v` w izolowanym katalogu zawierającym tylko dwa nowe pliki: 8/8 PASS; blob kodu c39d7e6e46ed77cdb3d54fd8a4a8a6e4eb76dca2, blob testów 6e8cf959a3e3dc938df1f55a238d3483c97eae90. Testy to syntetyczne kontrprzykłady konstrukcyjne, nie wyniki benchmarku. Pełne CI i odbiór exact HEAD odrębne. Nie uruchomiono generatora LLM, właściwego benchmarku ani sterowania fizycznego. T04: niezależna kwalifikacja rodzin, etykiety, precyzja i progi; bez wyników empirycznych.

## T03/T04: odbiór i parametry (2026-12-14)

Baza [514ee4f6a47131bc5a7250a50d0ba9c4eaaea25b](https://github.com/MatPomGit/arc-ai/commit/514ee4f6a47131bc5a7250a50d0ba9c4eaaea25b), [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49333689203). Naprawiono samowalidację domeny orakla: niezależne zbiory akcji i par wymagane także przy abstencji; ścisłe typy wejść bramki. Python 3.13.5, izolowane `python -m unittest discover -s tests -v`: 9/9 PASS; bloby e80787e1d9395250fc6e311bd2734875fbf246ea / 4ccb17b44dba68f73634f29a3d698d88b6531961. Odbiór techniczny T03 PASS, końcowe CI odrębne. T04: [plan](study.md#t04-kwalifikacja-i-precyzja-plan-010-2026-12-14), minimum 0,50, tolerancja 0,05, 940 planowanych rodzin (740 główny test); zgodność etykiet NOT_RUN. Brak benchmarku, aktywacji i zmiany deferred.

T04: [bank, rewizja i dowody](analysis/T04-bank.md), 940 rodzin / 1880 poleceń; schema 2, projekcja wejścia i komparator, 24/24 testy lokalne PASS. Estymand opisowy. Niezależna recenzja NOT_RUN; brak GO.

E3: 2 regresje, [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49357529122). E5: agregacja i pułap pokrycia.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; niezależna kwalifikacja etykiet, zamrożony symulator, porównywalne pokrycie i typy naruszeń. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
