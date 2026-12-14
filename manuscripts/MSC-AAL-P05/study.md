# MSC-AAL-P05 — Uczenie ciągłe indywidualnych rutyn ADL przy dryfie i brakach danych czujników

**Program:** `arc-ai` · **obszar:** `continual-learning-adl` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_UNVERIFIED_IDEA`.

## Projekt badania

**Przedmiot:** Uczenie ciągłe indywidualnych rutyn ADL przy dryfie i brakach danych czujników.

- **Proponowany wynik główny:** Wybrano chronologiczne test-before-train, regresję logistyczną i ograniczony bufor replay. Wynik główny: błąd zbalansowany po zmianie rutyny przy równym budżecie etykiet; zapominanie kontrolowane odrębnym progiem. Awarię czujnika i rzeczywisty dryf generować niezależnie.
- **Zakres i odrębność:** Odrębność porównawcza rozstrzygnięta pozytywnie w T01; kwalifikacja realizacji pozostaje warunkowa.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P03`.

## Warunkowe rozstrzygnięcie T01 (2026-12-13)

Wybrano chronologiczne test-before-train, regresję logistyczną i ograniczony bufor replay. Wynik główny: błąd zbalansowany po zmianie rutyny przy równym budżecie etykiet; zapominanie kontrolowane odrębnym progiem. Awarię czujnika i rzeczywisty dryf generować niezależnie. Szczegóły w main.tex i study.yaml. Nie aktywowano badania; protokół niezamrożony.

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


## Rozstrzygnięcie odrębności i kwalifikacja źródeł T01 (2026-12-14)

Odrębność naukowa: GO dla ograniczonego wkładu porównawczego (bez aktywacji badania). P03 mierzy wykrywanie oznaczonych anomalii (recall przy porównywalnym obciążeniu fałszywymi alarmami); P05 mierzy błąd klasyfikacji znanych klas po zmianie rutyny przy równym budżecie etykiet i ograniczeniu zapominania. POLICY-P02 dotyczy identyfikacji wartości polityki przy brakach zależnych od interwencji, a nie predykcyjnej adaptacji. P05 nie estymuje efektu interwencji, nie traktuje dryfu jako anomalii klinicznej i nie wykorzystuje etykiet alarmów jako ADL. Porównanie z Chua et al. (2022), DOI 10.3390/s22218458, oraz Hiremath i Plötz (2024), DOI 10.1109/ABC61795.2024.10651685, potwierdza istniejące badania adaptacji i retencji. Wkład P05 zawęża się do kontrolowanego porównania harmonogramu aktualizacji w stałym słowniku klas przy rozłącznych mechanizmach dryfu i braków. Nie twierdzimy, że brak identycznego badania został dowiedziony systematycznie.

Kandydat danych: CASAS, wersja z mapowanymi czujnikami, DOI 10.5281/zenodo.15708568, opis 189 domów; [NLM Dataset Catalog](https://datasetcatalog.nlm.nih.gov/dataset?q=0002113090) wskazuje CC BY 4.0. [Katalog CASAS](https://casas.wsu.edu/datasets/) wykazuje częściową anotację wielu serii. Metadane sprawdzono 14.12.2026; bez pobierania rekordów. Bezpośredni odczyt rekordu Zenodo niedostępny w użytym narzędziu. Niepotwierdzone: kompletność etykiet, niezależne znaczniki zmian rutyny i awarii, pochodzenie adnotacji, liczba kwalifikowanych domów, warunki prywatności i zgoda na przetwarzanie. Licencja katalogowa nie zastępuje tych wymagań. Dane rzeczywiste: NOT_VERIFIED; nie przypisuje się im przyczyn braków na podstawie samych luk ani zmian rutyny na podstawie predykcji ocenianego modelu.

Najkrótsza metodologicznie poprawna ścieżka: po właściwej autoryzacji kontrolowany eksperyment na całkowicie syntetycznych trajektoriach, bez nowych aplikacji i bez danych uczestników; źródło rzeczywiste pozostaje opcjonalnym rozszerzeniem po pełnej kwalifikacji. Protokół, generator i ewaluacja pozostają niewykonane. Status concept/deferred i decyzja o aktywacji pozostają bez zmian.

### Wykonalność konstrukcyjna ścieżki syntetycznej

Bez pobierania danych można zdefiniować skończony strumień ukrytych klas ADL, cech czujnikowych i masek obserwacji. Przykład wyłącznie analityczny: dwie klasy o równych prawdopodobieństwach, jedna cecha binarna z P(X=1|Y=0)=0,2 i P(X=1|Y=1)=0,8; po zadanym punkcie zmiany zamienić te prawdopodobieństwa. Niezależnie można wprowadzić maskę braków o zadanym harmonogramie, która nie zmienia ukrytej klasy ani generatora pełnych cech. To przykład istnienia rozdzielnych mechanizmów, nie finalny generator ani wynik symulacji. W czterech warunkach (brak obu zakłóceń, sam dryf, same braki, oba) możliwe jest porównanie chronologiczne na wspólnych realizacjach i z niezależnym znacznikiem zdarzeń dostępnym wyłącznie ocenie. Właściwe parametry, budżet faktycznie udostępnionych etykiet, harmonogramy i próg zapominania pozostają do ustalenia w T02 po GO. Nie zakłada się, że dryf i awarię zawsze da się zidentyfikować z samych obserwacji. Wykonalność konstrukcyjna: warunkowo TAK; realizacja, kwalifikacja generatora i autoryzacja aktywacji: niepotwierdzone. CASAS pozostaje poza bieżącą ścieżką, bez zmiany concept/deferred.

## Decyzja GO (2026-12-14)

Właściciel naukowy zaakceptował kontynuację metodologiczną dla wyłącznie syntetycznej ścieżki (PR #94; rejestr decyzji w ROADMAP.md). T02 obejmuje opracowanie protokołu przed kwalifikacją generatora. Nie potwierdzono wyników, nie zamrożono protokołu i nie uruchomiono eksperymentu. Dane rzeczywiste poza bieżącym zakresem.
