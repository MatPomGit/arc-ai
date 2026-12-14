# MSC-AGENT-P01 — Czasowo-przyczynowa proweniencja decyzji agentów przy asynchronicznych zdarzeniach AAL i HRI

**Program:** `arc-ai` · **obszar:** `causal-event-provenance-toctou` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_PROGRAM_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Czasowo-przyczynowa proweniencja decyzji agentów przy asynchronicznych zdarzeniach AAL i HRI.

- **Proponowany wynik główny:** interakcja polityki walidacji (z identyfikatorem inkarnacji lub bez) z restartem i utratą obserwacji, zgodnie z formalnym estymandem w [study.yaml](study.yaml).
- **Zakres i odrębność:** replikacja koncepcyjna i rozszerzenie porównawcze zaakceptowane metodologicznie w T01; bez twierdzenia o nowym mechanizmie.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-SYNC-P01`, `MSC-AAL-P04`, `MSC-HRI-P07`, `MSC-POLICY-P01`.

## Warunkowe rozstrzygnięcie T01 (2026-12-13)

Wybrano atomowe sprawdzenie wersji zasobów wraz z wykonaniem, epokę restartu i niezależny orakl zmian stanu. Wynik główny: niewykryte zatwierdzenia nieaktualnych przesłanek na wszystkie okazje decyzyjne, przy minimalnym pokryciu poprawnym wykonaniem. Komparator transakcyjny obowiązkowy; odrębność od wieku telemetrii SYNC-P03. Szczegóły w main.tex i study.yaml. Nie aktywowano badania; protokół niezamrożony.


## Protokół T02 (projekt, 2026-12-14)

Formalne definicje, estymand i status dowodów: [study.yaml](study.yaml), źródło kanoniczne parametrów. Jedna deterministyczna konfiguracja bazowa daje cztery sparowane komórki restart × utrata obserwacji oraz wszystkie polityki. Utrata dotyczy dostarczenia obserwacji, nie wykonania autorytatywnego zapisu. Restart producenta nie przywraca stanu świata i nie usuwa trwałego rejestru wykonanych operacji. Na etapie check przesłanka jest prawdziwa, a migawka spójna. Wspólny filtr otrzymanego jawnego unieważnienia, brak ponownego planowania i jeden zaplanowany moment efektu ograniczają dodatkowe czynniki.

Nieaktualna przesłanka: pełny predykat decyzji jest fałszywy bezpośrednio przed linearyzacją rzeczywistego efektu. Sama utrata obserwacji, wiek, zmiana wersji i niepewność nie oznaczają fałszu. Orakl rekonstruuje stan z niezależnego harmonogramu zapisów i rejestru rzeczywistych efektów, bez użycia tokenów, kodów zwrotnych ani logów polityki. W głównej analizie brak efektu daje zero błędu nieaktualności, lecz nie daje poprawnego wykonania. Podwójne i niewłaściwe efekty są osobnymi błędami.

Porównanie główne: atomowe V (numer lokalny) i E (inkarnacja oraz numer). Kontrola czasowa T, pełny predykat P i niezależna referencja szeregowalna S są komparatorami pomocniczymi. Wszystkie mają tę samą granicę efektu, rejestr ID operacji, wspólny filtr i horyzont. V i E przy zgodności tokenu korzystają z początkowej zweryfikowanej przesłanki; przy niezgodności obie atomowo sprawdzają pełny bieżący predykat. Niedostępny token lub predykat oznacza odrzucenie. Ścisłe warianty bez ponownej walidacji są ablacjami wtórnymi. Dostarczenie jawnego unieważnienia uruchamia wspólny filtr, a inne obserwacje nie odświeżają migawki. Mierzyć liczbę ponownych walidacji na okazję. Niezależnie od dostarczenia obserwacji zapis zmienia numer autorytatywnego tokenu; restart może go użyć ponownie. Własności poprawności referencji będą sprawdzane, nie zakładane.

Wynik główny to sparowana różnica różnic D11-D10-D01+D00, gdzie D jest różnicą ryzyka E-V. Ujemny wynik odpowiada hipotezie interakcji. Poprawne wykonanie liczymy wśród okazji kwalifikowalnych niezależnie od polityki (predykat prawdziwy przy zaplanowanym efekcie); projektowy próg 95% w każdej komórce dla obu głównych polityk jest kryterium inżynierskim, nie klinicznym. Brak kwalifikowalnych okazji nie daje PASS. Dla pełnej enumeracji raportować dokładne średnie w skończonym zbiorze, bez sztucznych p-value lub przedziałów ufności. Wagi konfiguracji ustalono w E4; manifest i sumy kontrolne zweryfikować po walidacji adaptera, przed autoryzowaną oceną. T03 i T04 mogą dotyczyć wyłącznie przygotowania i testów technicznych; nie uruchamiać badania. Protokół pozostaje niezamrożony.

## Weryfikacja projektu T02, E3 (2026-12-14)

Ścisła polityka E bez ponownej walidacji odrzuca poprawne decyzje po zmianie inkarnacji. Wspólna atomowa walidacja predykatu przy niezgodności tokenu usuwa ten strukturalny konflikt z kryterium pokrycia. Warunkowa poprawność E wynika z unikatowej inkarnacji, monotoniczności numeracji bez przepełnienia w obrębie inkarnacji, kompletności zależności, spójnej migawki i atomowej granicy efektu. Kontrprzykład dla V: migawka (a,0), zapis unieważniający przesłankę, restart do (b,0), utrata obserwacji unieważnienia. V uznaje numer za zgodny, E sprawdza aktualny predykat. Dostarczenie unieważnienia zatrzymuje obie polityki. Bez restartu monotoniczny numer uniemożliwia taki alias. Przy prawdziwym predykacie ponowna walidacja pozwala na wykonanie. Są to dedukcje i ręcznie opisane przypadki testowe, nie wyniki symulacji. Wymagać rodzin aliasujących i niealiasujących, zapisów nieszkodliwych i restartów bez zapisu, bez dobierania częstości po obserwacji wyników. Szczegóły w study.yaml.

## Kwalifikacja scenariuszy T02, E4 (2026-12-14)

Kanoniczne parametry i harmonogram: [study.yaml](study.yaml), metoda E4. Zbiór obejmuje pełny iloczyn trzech rodzin zmian stanu, dwóch początkowych numerów wersji i dwóch opóźnień; 12 konfiguracji, 48 komórek i 240 planowanych wykonań pięciu polityk. Reset licznika do zera przy zmianie inkarnacji, zachowanie stanu i kolejki transportowej, dostarczenie lub utrata wcześniej wyemitowanej obserwacji oraz wspólny atomowy moment efektu są jawnymi założeniami. W rodzinie bez zapisu utrata dotyczy obserwacji kontrolnej, nie unieważnienia. Równe wagi nie opisują częstości rzeczywistych awarii. Kontrola strukturalna Python (itertools.product, collections.Counter) potwierdziła 48 unikatowych komórek, cztery na konfigurację, 12 na poziom pary czynników, po osiem kwalifikowalnych i cztery niekwalifikowalne w każdej komórce czynnikowej oraz poprawną kolejność chwil. Nie wywołano polityk ani orakla. Testy implementacji oraz zamrożony manifest nadal wymagane.

## Walidacja T02, E5 (2026-12-14)

[Kontrole kontraktu](../../tests/test_agent_p01_protocol.py), blob `10748315ddd01c9aa96da2cc870c2b23e8a90789`: Python 3.13.5, polecenie `python tests/test_agent_p01_protocol.py -v`, 6/6 PASS na lokalnej identycznej treści testu, zdalny blob potwierdzony. Kontrole dotyczą konstrukcji planu i ręcznych przykładów algebraicznych; nie wywołano polityk, adaptera ani orakla. Przy ośmiu kwalifikowalnych okazjach w komórce progi 90%, 95% i 100% wymagają 8/8, dlatego analiza wrażliwości progów nie wnosi dodatkowej informacji. Raportować liczniki. Skorygowano przykład aliasu zgodnie z resetem do zera. Wniosek o bezpieczeństwie E jest warunkowy i analityczny; planowany benchmark sprawdza zgodność implementacji oraz wrażliwość na założenia, a nie niezależnie odkrywaną przewagę. Lokalny checkout niedostępny (DNS); pełna walidacja repozytorium i kompilacja bieżącego manuskryptu NOT_RUN. Protokół gotowy do odbioru projektu, niezamrożony i nieaktywowany.

## Stanowisko badawcze

**`ST-00`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-hri-console`** (`APP-ARC-08`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-carehome`** (`APP-ARC-09`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-audio`**: status `SCOPE_CONSOLIDATED_PLAN`, proponowana zależność przez `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-hri-console`, `app-carehome`. Brak potwierdzonej integracji.
- **`lib-ros`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-hri-console`, `app-carehome`. Brak potwierdzonej integracji.
- **`lib-track`**: status `NEW_SCAFFOLD_EXISTS`, proponowana zależność przez `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-hri-console`, `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
