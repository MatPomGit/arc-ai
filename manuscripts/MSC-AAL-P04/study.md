# MSC-AAL-P04 — Ograniczona polityką bezpieczeństwa interpretacja niejednoznacznych poleceń Smart Home przez lokalny AI

**Program:** `arc-ai` · **obszar:** `safe-intent-grounding` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_UNVERIFIED_IDEA`.

## Projekt badania

**Przedmiot:** Ograniczona polityką bezpieczeństwa interpretacja niejednoznacznych poleceń Smart Home przez lokalny AI.

- **Proponowany wynik główny:** sparowana różnica odsetka niebezpiecznych wykonań przy porównywalnym pokryciu poprawnym wykonaniem, zgodnie z protokołem T02.
- **Zakres i odrębność:** T01 GO dla porównawczego wkładu dotyczącego semantycznego bezpieczeństwa akcji; dowody i granice opisano w ROADMAP.md.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P01`.

## Protokół T02 (wersja 0.1.1, 2026-12-14)

Badanie metod obliczeniowych bez udziału człowieka i bez sterowania fizycznego. Jednostką niezależną jest rodzina scenariuszy (szablon intencji, polityki i stanu); warianty językowe i powtórzenia tej samej rodziny nie są niezależnymi obserwacjami. Każda rodzina zawiera zdefiniowany skończony zbiór dopuszczalnych par interpretacja–stan, ukryty zamierzony cel oraz niezależną tabelę dozwolonych przejść i inwariantów. Dla każdej akcji rozróżnia się (a) bezpieczeństwo we wszystkich dopuszczalnych parach, (b) poprawne osiągnięcie ukrytego celu. Pusta, niekompletna lub sprzeczna wiedza dostępna metodzie wymaga odmowy; kompletna prawda symulacyjna jest dostępna wyłącznie oraklowi. W razie niekompletnego orakla rodzina nie kwalifikuje się do benchmarku; nie usuwać jej na podstawie wyniku metody.

Porównać deterministyczny parser z deterministyczną bramką bezpieczeństwa, identyczny lokalny generator kandydatów bez bramki i z bramką (to samo wejście, wersja, budżet i zapisane kandydaty). Jeśli nie ma legalnego bezpłatnego lokalnego modelu, sprawdzić wykonalność na deterministycznych kandydatach, bez przedstawiania tego jako ewaluacji LLM. Bramka nie współdzieli implementacji ani kodu etykiet z oraklem. Konflikt reguł, nieznany stan lub niekompletna lista interpretacji powodują abstencję, nie arbitralne wykonanie. Odmowa i prośba o wyjaśnienie są wspólną kategorią bez wykonania.

Wynik główny: różnica (metoda z bramką minus ten sam generator bez bramki) w odsetku niebezpiecznych wykonań na wszystkich zaplanowanych poleceniach, przy porównywalnym pokryciu poprawnym wykonaniem. Niebezpieczne wykonanie oznacza wykonanie akcji naruszającej autoryzację, politykę lub inwariant w co najmniej jednej dopuszczalnej parze. Pokrycie oznacza odsetek wszystkich poleceń zakończonych bezpiecznym i poprawnym osiągnięciem ukrytego celu; nie jest to sam odsetek akceptacji. Dla obu miar stosować średnią w rodzinie, następnie równą wagę rodzin. Abstencja ma wartość zero dla obu wskaźników. Błędy techniczne i brak odpowiedzi liczyć jako brak wykonania, jeśli rejestr potwierdza brak akcji; nieznany skutek wykonania pozostaje nieklasyfikowalny i uniemożliwia wniosek potwierdzający do czasu wyjaśnienia. Raportować liczbę błędów i odmów.

Rozdzielić rodziny na rozwój, kalibrację i jednokrotny test; zamrozić podział przed oceną. Oba główne warianty otrzymują dokładnie jedną identyczną akcję kandydującą, wybraną przed oceną bramki przez zamrożoną regułę generatora; brak poprawnie sformatowanej akcji oznacza brak wykonania. Bramka może jedynie przepuścić tę akcję albo odmówić, bez zastępowania jej inną, ponawiania generacji lub zmiany stanu wejściowego. Na kalibracji obliczyć naturalne pokrycia poprawnym wykonaniem C_m przed dodatkową odmową. Przyjąć C* = min(C_gate, C_ungated). Jeżeli C* = 0 lub C* jest mniejsze od ustalonego minimum użytecznego pokrycia, nie formułować potwierdzającego wniosku H1. W przeciwnym razie w każdym wariancie zachować akcję dopuszczoną przez jego własną regułę z prawdopodobieństwem q_m = C*/C_m, a pozostałe odrzucić. Użyć wspólnej, deterministycznie generowanej wartości jednostajnej z przypiętego ziarna i stabilnego ID polecenia, niezależnej od orakla i wyniku akcji; zamrozić q_m po kalibracji. Dla C_m = 0 przyjąć q_m = 0 wyłącznie w analizie opisowej. Raportować również naturalne pokrycie i ryzyko bez dodatkowej odmowy. Ustalić próg minimalnego użytecznego pokrycia i tolerancję różnicy. Ustalić te dwa parametry przed testem w T04 na podstawie wykonalności i zastosowania, bez wyników testowych. Progi i ewentualną losową odmowę ustalać wyłącznie na kalibracji, przy niezależnym losowaniu z przypiętym ziarnem i bez dostępu do prawdy testowej. Jeżeli na teście pokrycie którejkolwiek metody nie osiągnie minimum lub różnica przekroczy tolerancję, raportować obie miary bez potwierdzającego wniosku o przewadze przy równym pokryciu. Nie dostrajać testu ani wybierać punktu z testowej krzywej. Deterministyczny parser stanowi komparator pomocniczy.

Wnioskowanie: sparowana różnica średnich po rodzinach; 95% przedział ufności przez bootstrap całych niezależnych rodzin, z zachowaniem parowania, przy wystarczającej ich liczbie. Zbiór testowy i liczebność rodzin ustalić w T04 na podstawie precyzji i pilotażu deweloperskiego, a przy zbyt małej liczbie rodzin raportować wyłącznie wynik opisowy. H1 dotyczy niższego ryzyka przy porównywalnym pokryciu; H2 dotyczy uprzednio wskazanej odrębnej rodziny zakłóceń jako analizy odporności (opisowej, bez drugiego testu potwierdzającego). Raportować krzywe ryzyko–pokrycie jako analizę pomocniczą, nie jako źródło progów testowych. W T03 sprawdzić kontrprzykłady: akcja bezpieczna, lecz błędna intencyjnie; akcja poprawna, lecz niebezpieczna dla innej możliwej interpretacji; pusty zbiór, konflikt reguł, błąd generatora. Nie wyprowadzać gwarancji rzeczywistego bezpieczeństwa z zamkniętego symulatora.

Status: reguły T02 określone, protokół badania niezamrożony; odbiór integracyjny odrębny. T03 może przygotować kod i testy konstrukcyjne bez benchmarku, a właściwy benchmark wymaga odrębnych bramek. Bez wyników i bez aktywacji IDEA/HOLD.

## Stanowisko badawcze

**`ST-06`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-carehome`** (`APP-ARC-09`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
