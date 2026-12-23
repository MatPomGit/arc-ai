# Roadmap: MSC-AAL-P01: Odporność Edge AI

Wersja 0.1.19, 2026-12-12. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21). Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od offline-first i uzgodnić niezintegrowaną rewizję metodologiczną z protokołem; sprawdzić [PR #16](https://github.com/MatPomGit/arc-ai/pull/16). | brak | GO |
| T02 | Uzgodnić definicję utraty zdarzeń i wspólny kontrakt architektur; zatwierdzony protokół. | T01 GO | PASS (PR) |
| T03 | Przygotować orakl efektów i adapter awarii; test odrzucenia, duplikacji i restartu. | T02 | PASS (PR) |
| T04 | Zweryfikować precyzję przy zerowej wariancji i niezależności scenariuszy; raport symulacji. | T03 | PASS (PR) |
| T05 | Wykonać sparowane przebiegi awarii i zachować nieudane realizacje; manifest. | T04 GO i wymagane zgody | PARTIAL |
| T06 | Zweryfikować wnioskowanie przy naruszeniach kontraktu i cenzorowaniu odzyskania; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Dowód częściowy T01: PR #16 scalony (11a3a91627e1c6b24c4da5b2eb193655aca1b202); aktualizacja estymandu w PR #81. Scabbard (doi:10.14778/3489496.3489515) i PGVal (doi:10.14778/3712221.3712227) ograniczają deklarację nowości; zaktualizowano manuskrypt i opis badania. Właściciel 2026-12-12 zaakceptował wkład porównawczy i wynik główny; GO dla T02, bez aktywacji.

E6: T05 PARTIAL, przygotowanie ACCEPT, [raport](analysis/T05-preparation.md), [recenzja](https://github.com/MatPomGit/arc-ai/pull/87#issuecomment-7659821848), [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49025765072), SHA 03433a874fdca67cece651330bbca5781d1193cd. 15/15 testów, E5-T05-01 zamknięta; benchmark NOT_RUN.

E6: T05 przygotowanie końcowe ACCEPT, [plan](analysis/T05-plan.md), [E5.6](https://github.com/MatPomGit/arc-ai/pull/87#issuecomment-7660019282), [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49026917390), SHA 7e06660dae07ab8087ac24821ff88aebc33ac546. 23/23 testów, E5-T05-02 zamknięta. T05 PARTIAL, benchmark NOT_RUN.

Następne: odbiór T05, zatwierdzenie wykonalności i GO; 8200+8200+20 par warunkowo, bez uruchomienia. Audyt 2026-12-13: [decyzja i kontrola](analysis/T05-plan.md).

E6: T04 PASS (PR), [kod](analysis/precision.py), [CSV](analysis/precision.csv), [E5.6 ACCEPT](https://github.com/MatPomGit/arc-ai/pull/87#issuecomment-7659526957), [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49023568920), SHA d05faea4559889e191750a10ea35867f0c64970f. 9600 replikacji, 7/7 testów, 32/32 kontroli CSV. Rekomendacja 8200 par warunkowa, nie GO do badań.

E6: T03 PASS (PR), [kod](analysis/aal_p01.py), [testy](../../tests/test_aal_p01.py), [E5.6 ACCEPT](https://github.com/MatPomGit/arc-ai/pull/87#issuecomment-7659351730), [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49022664293), SHA 6a01f089159dfecff2a45df17c06df4ddaa49841. 22/22 testów, 324/324 kombinacji; E5-T03-01 zamknięta. Bez merge.

### T01: rozstrzygnięcie częściowe na podstawie literatury (2026-12-08)

Zakres: ukierunkowany przegląd uzupełniający (nie systematyczny), zapytania „smart home edge cloud fault tolerance network outage benchmark”, „ambient assisted living edge fog computing fault tolerance privacy” oraz „offline-first synchronization local reasoning”. Porównanie z protokołem w rewizji [7439f0c](https://github.com/MatPomGit/arc-ai/commit/7439f0c42b74b65a697ce66976b703cc54ed4de3). Nie powtarzano sprawdzeń Scabbard i PGVal.

| Źródło i poziom dostępu | Bezpośrednie pokrycie problemu | Pozostała różnica względem proponowanego protokołu |
| --- | --- | --- |
| [Herrera i in. (2026), Future Internet, 18, 180](https://doi.org/10.3390/fi18040180), pełny tekst, sekcje 4 i 5 | Lokalne reguły, CRDT, odroczona synchronizacja, eksperymenty przy utracie łączności; przypadki logistyki i ochrony zdrowia. | Samo lokalne wnioskowanie i rekoncyliacja są znane. Potencjalną różnicą jest wspólna semantyka efektów zdarzeń AAL i audyt dozwolonych pól w obu ramionach. |
| [Nguyen-Van, Le-Anh i Le-Trung (2026), Discover Internet of Things, 6, 297](https://doi.org/10.1007/s43926-026-00578-2), pełny tekst, sekcje 4.6.7–4.6.8, publikacja 5 grudnia 2026 | Kontrolowane rozłączenie chmury, lokalna inferencja YOLO, trwały outbox, utrata potwierdzeń, restart, przepełnienie bufora, utrata i duplikacja rekordów oraz czas opróżniania kolejki; także ablacje. | Bezpośrednio podważa nowość odporności i pomiaru rekoncyliacji. Potencjalna różnica: porównanie dwóch trwałych architektur z tym samym f i budżetem przy jawnej bramce ujawnienia danych i niezależnym oraklu efektów. |
| [Real-Time Distributed Architecture for Remote Acoustic Elderly Monitoring in Residential-Scale Ambient Assisted Living Scenarios (2018), Sensors, 18, 2492](https://doi.org/10.3390/s18082492), pełny tekst, sekcja 6 | Lokalna detekcja zdarzeń AAL, ograniczenie eksportu surowych danych akustycznych i analiza awarii warstw sieci. | AAL oraz prywatność nie stanowią samodzielnej nowości; pozostaje sprawdzić, czy równoważny kontrakt i sparowane porównanie mają wartość niezależną od zastosowania. |
| [Ali i in., From AI Silos to Coordinated Intelligence](https://doi.org/10.1002/nem.70063), abstrakt wydawcy, online 23 listopada 2026, rocznik 2027 | Symulacja ns-3 porównująca koordynację lokalną i chmurową, ciągłość działania bez Internetu, odzyskanie po awarii wielu węzłów i restart kontrolera. | Istotne ryzyko nakładania się; pełna równoważność protokołu UNAVAILABLE (odczyt abstraktu). |

**Historyczne rozstrzygnięcie metodologiczne.** Kontrprzykład analityczny: przy dostatecznych buforach i poprawnej rekoncyliacji przed wspólnym terminem M_local = M_cloud = 0, choć lokalne efekty mogą wystąpić podczas przerwy, a zdalne po niej. Poprzedni estymand nie mierzył ciągłości usług. Nie osłabiać komparatora ani dobierać scenariuszy według kontrastu.

**Historyczna rekomendacja T01 (2026-12-08): HOLD.** Nakładanie się literatury; równoważność kontraktu nierozstrzygnięta, pełny tekst Ali i in. niedostępny. Wówczas oczekiwano decyzji właściciela.


### T01: rekomendacja po zmianie kryterium wkładu (2026-12-12)

Polityka AGENTS.md z 10 grudnia dopuszcza wkład porównawczy lub replikacyjny. Rekomendacja: **GO warunkowe dla opracowania protokołu T02**, nie dla aktywacji badań. Samo pokrycie z literaturą nie uzasadnia HOLD. Wkład: porównanie przy równoważnym kontrakcie efektów i ujawniania danych, bez deklaracji pierwszeństwa. Ponowny odczyt abstraktu Ali i in. (doi:10.1002/nem.70063) potwierdza porównanie ciągłości usług z architekturą chmurową w ns-3; pełny tekst UNAVAILABLE. Równoważność pozostaje nierozstrzygnięta.

**Propozycja do akceptacji:** w T02 przyjąć niedotrzymanie terminu usługi AAL jako wynik główny, zachowując obecną miarę rekoncyliacji jako wtórną. Niech c_ai oznacza czas pierwszego poprawnego efektu według orakla (nieskończoność przy braku), t_i czas generacji zdarzenia, tau_k wspólny względny termin klasy usługi, R koniec rekoncyliacji. Przy t_i + tau_k <= R i wspólnym zbiorze N zdarzeń:

- L_service = count(c_ai > t_i + tau_k)/N;
- L_reconciliation = count(c_ai > R)/N;
- L_service - L_reconciliation = odsetek poprawnych efektów po terminie usługi, lecz do R. Stąd 0 <= L_reconciliation <= L_service <= 1.

Obie miary obejmują odrzucenia bez poprawnego efektu; zachować parowanie i wagi warstw. Przykład analityczny (nie symulacja): zdarzenie w chwili 0, przerwa 60 s, termin 1 s, lokalny efekt po 0,1 s, zdalny po 60,1 s, R = 360 s. Kontrast local minus cloud wynosi -1 dla usługi, 0 dla rekoncyliacji. Naruszenia ujawnienia, błędne i podwójne efekty pozostają odrębnymi naruszeniami kontraktu. Terminy uzasadnić semantyką usługi przed zamrożeniem, nie obserwowanym kontrastem. Właściciel zaakceptował propozycję 2026-12-12 (T01 GO). T02: rewizja protokołu w [PR #87](https://github.com/MatPomGit/arc-ai/pull/87); termin 1 s jest inżynierski, nie kliniczny. E6: T02 PASS (PR), [E5.6 ACCEPT](https://github.com/MatPomGit/arc-ai/pull/87#issuecomment-7659167161), [CI PASS](https://github.com/MatPomGit/arc-ai/actions/runs/49021505192), SHA 001db36c6186af5d725b8dcd3bc1e69087fa6cb9. E5-P01-01 zamknięta. Bez merge i aktywacji; deferred, protokół niezamrożony.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; sparowane awarie, nieudane realizacje, cenzorowanie odzyskania; twierdzenia ograniczone do zweryfikowanego systemu. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
