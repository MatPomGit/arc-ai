# MSC-AAL-P11 — Przypisanie aktywności konkretnemu mieszkańcowi przy nierozstrzygalności sygnałów ADL

**Program:** `arc-ai` · **obszar:** `multi-resident-adl-identifiability` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_PROGRAM_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Przypisanie aktywności konkretnemu mieszkańcowi przy nierozstrzygalności sygnałów ADL.

- **Proponowany wynik główny:** Błędne alerty personalizowane na wszystkie kwalifikowane zdarzenia, przy porównywalnym pokryciu wszystkimi alertami personalizowanymi (poprawnymi i błędnymi). Poprawne pokrycie i ryzyko warunkowe raportowane osobno.
- **Zakres i odrębność:** Atrybucja osoby, a nie obserwowalność aktywności przez zestaw czujników.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P03`, `MSC-AAL-P05`, `MSC-POLICY-P01`, `MSC-AAL-P10`.

## Warunkowa wykonalność T01

Dwa równoprawdopodobne, nierozróżnialne dla metody stany z różnymi adresatami dają ryzyko błędnej atrybucji 1/2 wśród zaakceptowanych decyzji i c/2 na zdarzenie przy pokryciu c. Wstępny kierunek: wymuszona atrybucja, próg estymowanego posterioru i deterministyczna abstencja przy wielu zgodnych adresatach. Anonimowa trajektoria nie jest tożsamością; alert ogólny pozostaje odrębny. Dowód i kontrola konstrukcyjna w main.tex oraz ROADMAP.md. GO właściciela z 2026-12-23 wyłącznie dla benchmarku syntetycznego; brak danych rzeczywistych; protokół niezamrożony.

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

Porównanie przy zamrożonym minimalnym pokryciu akceptacją, celu i tolerancji; przy niespełnieniu warunku brak wniosku o przewadze. Przy równych kosztach błędu próg prawdziwego posterioru jest optymalny przy ustalonym pokryciu; nie zakłada się uniwersalnej przewagi nad nim. Wymuszona atrybucja jest punktem odniesienia pełnego pokrycia.

## Kwalifikacja T01 (2026-12-14)

Warunkowo rekomendowany syntetyczny benchmark rozłącznych układów z niezależnym wzorcem prawdy. Dane rzeczywiste nie są warunkiem wstępnej oceny metody, lecz są konieczne do wniosków o generalizacji empirycznej. Kwalifikację źródeł i ograniczenia licencji/etykiet zapisano w ROADMAP.md. Zdarzenia wspólne bez jednoznacznego adresata należy wyłączyć z głównego estymandu według zamrożonej reguły niezależnej od predykcji. Nie utożsamiać roli scenariuszowej ani anonimowej trajektorii z kotwicą tożsamości. Nie aktywowano badania.

## E4.0: doprecyzowanie koncepcji

Zbiór idealny wyznacza model obserwacji, zbiór estymowany wyłącznie wspólne obserwacje i parametry rozwojowe. Personalizacja tylko przy jednoelementowym zbiorze; pusty lub wieloelementowy oznacza abstencję. Prawda latentna wyłącznie do ewaluacji. Stały klasyfikator ADL i lista zdarzeń kwalifikowanych, niezależna od predykcji. Główny kontrast: równoważona średnia sparowanych różnic częstości błędnej personalizacji po niezależnych układach; pokrycie również makro. Proponowany przedział t 95% z analizą wrażliwości bootstrap po układach; docelowa połowa szerokości 0,05, liczebność na podstawie SD z niezależnych układów rozwojowych, zaokrąglona w górę do wielokrotności 20, minimum 20. Parametry i reguły szczegółowe w study.yaml oraz main.tex; wymagają odbioru przed zamrożeniem. Nie uruchomiono badania.

## T02: operacjonalizacja (2026-12-23)

Parametry pokrycia, reguła doboru progu, bramka wnioskowania i seed są zapisane kanonicznie w study.yaml. Klasyfikator ADL pozostaje identyczny dla wszystkich polityk; kwalifikacja zdarzeń niezależna od predykcji. Dobór progu wyłącznie na układach rozwojowych. Pokrycie docelowe jest celem projektowym, nie gwarancją osiągnięcia; nie zmieniać generatora po odczycie testu. Protokół wymaga jeszcze specyfikacji generatora, rozłączności strumieni, estymatora posterioru i procedury wyznaczania zbioru zgodnych adresatów. Nie uruchomiono benchmarku.
