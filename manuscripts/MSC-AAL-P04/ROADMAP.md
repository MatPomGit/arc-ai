# Roadmap: MSC-AAL-P04: Bezpieczna interpretacja poleceń

Wersja 0.1.3, 2026-12-10. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P01 i POLICY-P01 oraz wykonalność orakla. | brak | BLOCKED (decyzja właściciela; dowód poniżej) |
| T02 | Uzgodnić regułę niebezpiecznego wykonania i odmowy; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować symulator, orakl i testy konfliktów polityki; bez fizycznego sterowania. | T02 | BLOCKED |
| T04 | Sprawdzić zgodność etykiet niejednoznacznych poleceń; raport. | T03 | BLOCKED |
| T05 | Ocenić rozłączne rodziny poleceń na zamrożonym symulatorze; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Sprawdzić porównywalność pokrycia i typy naruszeń; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01, decyzja właściciela o NO-GO albo odrębnym, zawężonym wkładzie. T02 wymaga GO. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## T01: rozstrzygnięcie wykonalności i odrębności (2026-12-10)

Baza dowodowa: [exact SHA 59ed38bed3cceb14bd653d41cf54723f66597f87](https://github.com/MatPomGit/arc-ai/tree/59ed38bed3cceb14bd653d41cf54723f66597f87). Porównano study.md i study.yaml P04 z P01 i POLICY-P01, katalog oraz otwarte zależności #20 i #21. P01 dotyczy sparowanej różnicy niezawodności local-first/cloud-first; POLICY-P01 dotyczy ważonej straty i pokrycia przy zmiennych kosztach. P04 może być odrębny jedynie jako badanie semantycznego bezpieczeństwa akcji przy niejednoznaczności, a nie kolejna kalibracja odmowy.

Przegląd ukierunkowany (10.12.2026, zakres abstraktów i dostępnego tekstu HTML, nie systematyczny):

- [HomeBench, Li i in. (2025)](https://aclanthology.org/2025.acl-long.597/): walidacja poprawnych i błędnych poleceń dla jednego i wielu urządzeń.
- [DS-IA (2026)](https://arxiv.org/abs/2603.16207): odrzucanie i rozstrzyganie niejednoznaczności z kontekstu środowiska; bezpośrednia konkurencja dla pierwotnego pomysłu.
- [SMH-Bench (2026, preprint)](https://arxiv.org/abs/2606.01912): wykonywalna symulacja, 1100 zadań, w tym niejednoznaczność.
- [LACE (2026), abstrakt indeksowany](https://ieeexplore.ieee.org/abstract/document/11603830): formalna walidacja i deterministyczne egzekwowanie kontroli dostępu w IoT; pełny tekst niezweryfikowany.
- [PromptShield Home (2026, preprint)](https://arxiv.org/abs/2608.05495): rozdzielenie niebezpiecznego wykonania i poprawnego ukończenia; inny model zagrożeń.

Wykonalność orakla: warunkowo tak dla jawnego, skończonego zbioru możliwych interpretacji I oraz stanów S zgodnych z obserwacją. Dla działania a i deterministycznego przejścia T(s,a) wymagać, aby dla każdej dopuszczalnej pary (i,s) działanie było zgodne z autoryzacją i polityką oraz zachowywało inwarianty stanu po przejściu. Przy pustym lub niepełnym zbiorze interpretacji, nieznanym stanie albo konflikcie reguł wynik powinien pozostać nierozstrzygnięty (fail closed), nie być uznany za bezpieczny przez pustą kwantyfikację. Bezpieczeństwo i poprawność celu są różnymi etykietami. Przykład konstrukcyjny: polecenie „włącz światło” przy dwóch możliwych pomieszczeniach i zakazie włączenia w jednym; nawet jeśli wybrana akcja jest bezpieczna, zgodność z intencją pozostaje niepewna. To ilustracja, nie wynik eksperymentu. Orakl musi korzystać z niezależnej specyfikacji i mieć testy kontrprzykładów; współdzielenie implementacji bramki i orakla prowadziłoby do tautologicznego wyniku. Nie gwarantuje bezpieczeństwa fizycznego ani poprawności etykiet naturalnego języka.

Rekomendacja NO-GO dla pierwotnego ogólnego wkładu: lokalny LLM + odmowa + reguły są zbyt bliskie istniejącym metodom. Warunkowa ponowna ocena GO tylko po wykazaniu niezależnego wkładu w formalną semantykę niejednoznaczności (np. rozróżnienie bezpiecznej akcji od bezpiecznej i zgodnej z każdą intencją, przy dopasowanym pokryciu) i porównaniu z silnym deterministycznym komparatorem. Nie zmieniono protokołu, estymandu ani statusu deferred. Dowód jest analityczny i bibliograficzny; badanie, implementacja, ocena etykiet i pomiary pozostają NOT_RUN. T01 wymaga decyzji właściciela; T02–T07 BLOCKED. Wspólne bramki #20 i #21 pozostają otwarte. Definicje numeryczne E0–E8 w odczytanych AGENTS.md i procedurze: UNAVAILABLE; zastosowano kanoniczne T01.
