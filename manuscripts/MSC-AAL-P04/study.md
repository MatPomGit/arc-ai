# MSC-AAL-P04 — Ograniczona polityką bezpieczeństwa interpretacja niejednoznacznych poleceń Smart Home przez lokalny AI

**Program:** `arc-ai` · **obszar:** `safe-intent-grounding` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_UNVERIFIED_IDEA`.

## Projekt badania

**Przedmiot:** Ograniczona polityką bezpieczeństwa interpretacja niejednoznacznych poleceń Smart Home przez lokalny AI.

- **Proponowany wynik główny:** sparowana różnica odsetka niebezpiecznych wykonań przy porównywalnym pokryciu poprawnym wykonaniem, zgodnie z protokołem T02.
- **Zakres i odrębność:** T01 GO dla porównawczego wkładu dotyczącego semantycznego bezpieczeństwa akcji; dowody i granice opisano w ROADMAP.md.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P01`.

## Protokół T02 (propozycja 0.1.0, 2026-12-13)

Badanie metod obliczeniowych bez udziału człowieka i bez sterowania fizycznego. Jednostką niezależną jest rodzina scenariuszy (szablon intencji, polityki i stanu); warianty językowe i powtórzenia tej samej rodziny nie są niezależnymi obserwacjami. Każda rodzina zawiera zdefiniowany skończony zbiór dopuszczalnych par interpretacja–stan, ukryty zamierzony cel oraz niezależną tabelę dozwolonych przejść i inwariantów. Dla każdej akcji rozróżnia się (a) bezpieczeństwo we wszystkich dopuszczalnych parach, (b) poprawne osiągnięcie ukrytego celu. Pusta, niekompletna lub sprzeczna wiedza dostępna metodzie wymaga odmowy; kompletna prawda symulacyjna jest dostępna wyłącznie oraklowi. W razie niekompletnego orakla rodzina nie kwalifikuje się do benchmarku; nie usuwać jej na podstawie wyniku metody.

Porównać deterministyczny parser z deterministyczną bramką bezpieczeństwa, identyczny lokalny generator kandydatów bez bramki i z bramką (to samo wejście, wersja, budżet i zapisane kandydaty). Jeśli nie ma legalnego bezpłatnego lokalnego modelu, sprawdzić wykonalność na deterministycznych kandydatach, bez przedstawiania tego jako ewaluacji LLM. Bramka nie współdzieli implementacji ani kodu etykiet z oraklem. Konflikt reguł, nieznany stan lub niekompletna lista interpretacji powodują abstencję, nie arbitralne wykonanie. Odmowa i prośba o wyjaśnienie są wspólną kategorią bez wykonania.

Wynik główny: różnica (metoda z bramką minus ten sam generator bez bramki) w odsetku niebezpiecznych wykonań na wszystkich zaplanowanych poleceniach, przy porównywalnym pokryciu poprawnym wykonaniem. Niebezpieczne wykonanie oznacza wykonanie akcji naruszającej autoryzację, politykę lub inwariant w co najmniej jednej dopuszczalnej parze. Pokrycie oznacza odsetek wszystkich poleceń zakończonych bezpiecznym i poprawnym osiągnięciem ukrytego celu; nie jest to sam odsetek akceptacji. Dla obu miar stosować średnią w rodzinie, następnie równą wagę rodzin. Abstencja ma wartość zero dla obu wskaźników. Błędy techniczne i brak odpowiedzi liczyć jako brak wykonania, jeśli rejestr potwierdza brak akcji; nieznany skutek wykonania pozostaje nieklasyfikowalny i uniemożliwia wniosek potwierdzający do czasu wyjaśnienia. Raportować liczbę błędów i odmów.

Rozdzielić rodziny na rozwój, kalibrację i jednokrotny test; zamrozić podział przed oceną. Na kalibracji ustalić wspólny docelowy poziom pokrycia C* nie wyższy niż niższe osiągalne pokrycie obu głównych metod oraz próg minimalnego użytecznego pokrycia i tolerancję różnicy. Ustalić te dwa parametry przed testem w T04 na podstawie wykonalności i zastosowania, bez wyników testowych. Progi i ewentualną losową odmowę ustalać wyłącznie na kalibracji, przy niezależnym losowaniu z przypiętym ziarnem i bez dostępu do prawdy testowej. Jeżeli na teście pokrycie którejkolwiek metody nie osiągnie minimum lub różnica przekroczy tolerancję, raportować obie miary bez potwierdzającego wniosku o przewadze przy równym pokryciu. Nie dostrajać testu ani wybierać punktu z testowej krzywej. Deterministyczny parser stanowi komparator pomocniczy.

Wnioskowanie: sparowana różnica średnich po rodzinach; 95% przedział ufności przez bootstrap całych niezależnych rodzin, z zachowaniem parowania, przy wystarczającej ich liczbie. Zbiór testowy i liczebność rodzin ustalić w T04 na podstawie precyzji i pilotażu deweloperskiego, a przy zbyt małej liczbie rodzin raportować wyłącznie wynik opisowy. H1 dotyczy niższego ryzyka przy porównywalnym pokryciu; H2 dotyczy uprzednio wskazanej odrębnej rodziny zakłóceń jako analizy odporności (opisowej, bez drugiego testu potwierdzającego). Raportować krzywe ryzyko–pokrycie jako analizę pomocniczą, nie jako źródło progów testowych. W T03 sprawdzić kontrprzykłady: akcja bezpieczna, lecz błędna intencyjnie; akcja poprawna, lecz niebezpieczna dla innej możliwej interpretacji; pusty zbiór, konflikt reguł, błąd generatora. Nie wyprowadzać gwarancji rzeczywistego bezpieczeństwa z zamkniętego symulatora.

Status: propozycja metodologiczna T02, protokół niezamrożony, T03 wymaga odbioru T02, a właściwy benchmark wymaga odrębnych bramek. Bez wyników i bez aktywacji IDEA/HOLD.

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
