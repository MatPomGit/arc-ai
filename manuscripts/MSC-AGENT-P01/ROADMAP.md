# Roadmap: MSC-AGENT-P01: Proweniencja decyzji

Wersja 0.1.8, 2026-12-14. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć nowość względem TOCTOU, transakcji i SYNC-P03. | brak | GO |
| T02 | Uzgodnić definicję nieaktualnej przesłanki i orakla; protokół. | T01 GO | PASS (PR) |
| T03 | Przygotować adapter replay współbieżności i testy restartów; bez fizycznego wdrożenia. | T02 | PLANNED |
| T04 | Sprawdzić kontrprzykłady i równoważność semantyki komparatorów; raport. | T03 | BLOCKED |
| T05 | Uruchomić zamrożone rodziny zdarzeń; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić narzut, błędy detekcji i granice założeń przyczynowych; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T03, adapter i testy techniczne, bez aktywacji. Odbiór: dowód i exact SHA. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 75c158ba7ceb295286144bc74fb063cdcc350c5d. Wybrano atomowe sprawdzenie wersji zasobów wraz z wykonaniem, epokę restartu i niezależny orakl zmian stanu. Wynik główny: niewykryte zatwierdzenia nieaktualnych przesłanek na wszystkie okazje decyzyjne, przy minimalnym pokryciu poprawnym wykonaniem. Komparator transakcyjny obowiązkowy; odrębność od wieku telemetrii SYNC-P03. Punkt odniesienia: Lamport (1978), https://doi.org/10.1145/359545.359563. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.

## Uzupełnienie dowodów T01 (2026-12-14)

Baza: `e4ef6b4528ab83d08100f9d5265f6a76259ed114`. Przegląd ukierunkowany: nie przypisywać nowości mechanizmom walidacji wersji, atomowości, epokom ani samemu zastosowaniu TOCTOU u agentów. Najbliższą pracą jest ShiftGuard; dotychczasowe H1 jest głównie kontrolą pozytywną. Wartość potencjalnej replikacji i rozszerzenia dotyczy utraty ciągłości obserwacji i proweniencji podczas restartu, a nie samej przewagi nad zegarem.

| Źródło (zweryfikowana publikacja lub preprint) | Zbieżność i konsekwencja |
| --- | --- |
| Kung i Robinson (1981), [On optimistic methods for concurrency control](https://doi.org/10.1145/319566.319567) | Walidacja przed zapisem jest mechanizmem klasycznym. |
| Burrows (2006), [Chubby](https://static.usenix.org/events/osdi06/tech/full_papers/burrows/burrows_html/) | Sekwencery weryfikowane przez odbiorcę chronią przed spóźnionymi operacjami; epoka nie jest nowym mechanizmem. |
| Ahsan i in. (2021), [SafeHome](https://doi.org/10.1145/3447786.3456261) | Atomowość i równoważność szeregową badano już dla współbieżnych rutyn domowych. |
| Lilienthal i Hong (2025), [TOCTOU-Bench](https://arxiv.org/abs/2508.17155) | Luki check-use u agentów narzędziowych; nie deklarować pierwszego benchmarku TOCTOU agentów. |
| Zheng i in. (2026), [ShiftGuard v3](https://arxiv.org/html/2609.29522v3), sekcje III–VI | Najbliższy: sparowane odtworzenie zmian szkodliwych i nieszkodliwych, pochodzenie tokenów, bramki predykatowe i wersji, niezależny checker, PostgreSQL, duplikaty oraz niepełne kontrakty.  |
| Mysore Basavaraju (2026), [SVBE](https://doi.org/10.2139/ssrn.7472480) | Walidacja semantyczna w momencie efektu i porównanie OCC/CAS/SERIALIZABLE; komparator predykatowy jest konieczny. |
| Mohammadi i in. (2026), [Atomix v2](https://arxiv.org/abs/2602.14849v2); Chen i in. (2026), [Cordon](https://arxiv.org/abs/2606.17573) | Granice transakcji, pochodzenie efektów, odzyskiwanie i kontrola skutków zewnętrznych. Nie utożsamiać lokalnego atomowego zapisu z gwarancją efektu zewnętrznego. |
| Khan (2026), [Concurrency anomalies](https://arxiv.org/abs/2606.17182); Lyu i in. (2026), [CoAgent](https://arxiv.org/abs/2606.15376); Zhang i Huang (2026), [TMerge](https://arxiv.org/abs/2612.14219) | Istnieją formalizacja anomalii agentów, naprawa zależnych działań oraz walidowane odtwarzanie. Nie deklarować nowej teorii przyczynowości ani nowej serializowalności. |

Kwalifikacja materiału: własne deterministyczne ślady syntetyczne, bez danych osób, LLM, usług zewnętrznych, kopii cudzych benchmarków i urządzeń; formalny stan symulatora niezależny od obserwowanego przez agenta strumienia. Wykonalne bez kosztów i zależności zewnętrznych; kod, ślady, licencja artefaktów, zamrożony manifest i zgoda na wykonanie pozostają NOT_RUN lub NOT_VERIFIED. 

Wąski kontrast do rozważenia w T02 po GO: identyczne intencje, prawdziwe przejścia i warunki efektu, warianty epoki procesu z ponownym użyciem numeru wersji, utraty/duplikacji/zmiany kolejności obserwacji oraz restartu po zatwierdzeniu przed potwierdzeniem. Porównać bramkę wieku, atomową bramkę wersji z epoką i bez, atomową walidację pełnego predykatu oraz referencję szeregową obejmującą te same predykaty i rejestr ID operacji. Niepełna proweniencja nie może sama dowodzić nieaktualności: odróżnić brak możliwości weryfikacji, faktycznie niespełniony predykat, zmianę nieszkodliwą i powtórzenie efektu. Nie zaliczać abstencji ani efektu wykonanego przez innego aktora jako poprawnego wykonania przez badaną politykę. Porównanie z MSC-SYNC-P03: skrzyżować wiek i faktyczne unieważnienie przesłanki (oba poziomy każdego czynnika); wiek jest kontrolą, nie główną zmienną tego manuskryptu.

Decyzja T01: wykonalność techniczna proponowanej ścieżki syntetycznej warunkowo dodatnia; odrębna wartość naukowa wymaga precyzyjnego kontrastu awarii ciągłości proweniencji względem ShiftGuard i Atomix, nie wystarczy demonstracja OCC. Brak dowodu, że inne prace nie obejmują identycznego kontrastu. Status PARTIAL, bez aktywacji i bez zamrożenia protokołu. Nie uruchomiono eksperymentu.

## Odbiór naukowy T01 (2026-12-14)

Dowód: [Related work i bibliografia, exact SHA](https://github.com/MatPomGit/arc-ai/tree/0acc7a36c2bba004b71585bc4685d8c38655cd68/manuscripts/MSC-AGENT-P01), PR [#104](https://github.com/MatPomGit/arc-ai/pull/104). Odczytano pełne teksty: ShiftGuard v3 (III–VI, VIII, dodatki A–C) obejmuje również timeout po commit; Atomix v2 (3, 4, dodatek D.1–D.3) testuje granice awarii i nie gwarantuje semantycznej walidacji bez hooka; Cordon v1 (3.3–3.5, 4.5–4.6, 6) obejmuje trwałą proweniencję i odzyskiwanie niepewnych efektów. Bez roszczenia do nowości mechanizmu.

GO dla replikacji i rozszerzenia: kontrast 2 × 2 (restart producenta obserwacji × utrata istotnej obserwacji), identyczne intencje, przejścia stanu, warunki efektu i kontrola wieku. Porównać token wersji runtime bez/z inkarnacją producenta, pełny predykat atomowy z trwałym rejestrem ID oraz równoważną referencję szeregową; bramka czasu to kontrola pozytywna. Powtórzenie i kolejność zdarzeń to warunki wtórne. T02: orakl, aliasowanie tokenów, granice transakcji, pokrycie i kontrast interakcji. Protokół niezamrożony. Materiał syntetyczny; eksperyment NOT_RUN. Zachować deferred. GO dotyczy przygotowania protokołu, nie aktywacji, pomiarów, publikacji ani wdrożenia.

## T02, E2 (2026-12-14)

Projekt protokołu: [study.yaml, study.md i main.tex, exact SHA](https://github.com/MatPomGit/arc-ai/tree/71213f96ded4dbf2974162bc1d2205e24fcfcaad/manuscripts/MSC-AGENT-P01). Ustalono estymand interakcji, niezależny orakl, wspólne granice efektu, próg pokrycia i plan skończonej enumeracji. E3: [korekta projektu, exact SHA](https://github.com/MatPomGit/arc-ai/tree/53895c3e032d34242517c40b6d2b697a7f97192a/manuscripts/MSC-AGENT-P01). Atomowy fallback, argument bezpieczeństwa i kontrprzykład V w study.yaml. E4: [scenariusze](study.yaml), [dowód](study.md), [SHA](https://github.com/MatPomGit/arc-ai/commit/942013d61d740c234df17ce77f85a3c45e5bfc53). 12 baz, 48 komórek, 240 planowanych wykonań; struktura PASS. E5: [6/6 PASS](../../tests/test_agent_p01_protocol.py), [SHA](https://github.com/MatPomGit/arc-ai/commit/dac1ec1d61fed17c38a85030d3fc0e36cf35d3a4); study.md. E6: ACCEPT projektu, [SHA](https://github.com/MatPomGit/arc-ai/commit/9fb02101e71d6c242261ed912e59b0af373a8308). Odtworzono 6/6 testów (identyczny blob, Python 3.13.5). T02 PASS (PR); T03 przygotowanie adaptera. Bez zamrożenia, wykonania badania i aktywacji; CI i kompilacja niepotwierdzone.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; zamrożone rodziny zdarzeń, równoważność komparatorów, narzut i granice założeń przyczynowych. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
