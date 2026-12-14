# MSC-POLICY-P01 — Kosztowo kalibrowana abstencja w systemach asystujących: XR, AAL i symulowane HRI

**Program:** `arc-ai` · **obszar:** `portable-uncertainty-abstention` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_DOMAIN_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Kosztowo kalibrowana abstencja w systemach asystujących: XR, AAL i symulowane HRI.

- **Proponowany wynik główny:** Wybrano analityczną decyzję Bayesa zamiast dodatkowego uczenia polityki: próg 1−C_R/C_E. Główny wynik to różnica znormalizowanej straty wobec stałego progu, przy jawnych kosztach i rozłącznych domenach kalibracji. Kontrola Python: 4/4 przypadki dla progu 0,8; brak benchmarku transferu.
- **Zakres i odrębność:** T01 GO dla porównawczego wkładu metodologicznego, bez aktywacji badań; odrębność i literatura w ROADMAP.md.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AFFECT-P06`, `MSC-AR-P17`, `MSC-AR-P25`, `MSC-AAL-P04`, `MSC-HRI-P07`.

## Warunkowe rozstrzygnięcie T01 (2026-12-13)

Wybrano analityczną decyzję Bayesa zamiast dodatkowego uczenia polityki: próg 1−C_R/C_E. Główny wynik to różnica znormalizowanej straty wobec stałego progu, przy jawnych kosztach i rozłącznych domenach kalibracji. Kontrola Python: 4/4 przypadki dla progu 0,8; brak benchmarku transferu. Szczegóły w main.tex i study.yaml. Nie aktywowano badania; protokół niezamrożony.

## Protokół T02 (propozycja 0.1.0, 2026-12-14)

Ścieżka wyłącznie syntetyczna, bez udziału człowieka i fizycznego sterowania. Jednostka niezależna: rodzina scenariusza w jednej z trzech ustalonych domen. Autorskie mechanizmy generowania score s: XR s=0,05+0,9 max(U1,U2) (wybór kandydata), AAL s=(K+1)/6, K|U ~ Binomial(4,U) (zgodność intencji), HRI s=0,05+0,9 U1 U2 (łączna wykonalność); U są niezależnymi losowaniami jednostajnymi (0,1). W źródle Y|s ~ Bernoulli(s). W celu q=logistic(logit(s)+delta), delta w {-ln 2,0,ln 2}. To kontrolowane konstrukcje hipotetyczne, nie walidowane modele domen; wspólna kalibracja nominalna celowa. Nie wnioskować o rzeczywistych szkodach.

Strata znormalizowana L(a;q,r)=a(1-q)+(1-a)r, r=C_R/C_E w {0,1; 0,3; 0,5}, C_E>0, poprawne działanie kosztuje zero. Dla każdej domeny docelowej kalibrator logistyczny logit(s) dopasować na dwóch pozostałych (równe wagi domen; średni log-loss plus 0,0001 razy kwadrat normy obu współczynników). Na rozłącznej próbie źródłowej wybrać jeden próg z siatki 0:0,01:1 minimalizujący obserwowaną stratę równoważoną po domenach i kosztach, przy remisie największy próg. Obie metody dostają identyczne p, przy równości p z progiem abstencja. Adaptacyjna stosuje 1-r, stała nie zmienia progu w zależności od kosztu. Orakl zna q i r; metody nie mają dostępu do q, delta ani etykiet docelowych w kalibracji lub wyborze progu.

H1: średnia różnica straty metody adaptacyjnej minus stała jest ujemna. Każda niezależna rodzina testowa jest wspólna dla metod i 9 kombinacji kosztu i przesunięcia; użyć znanego syntetycznego q do oczekiwanej straty (nie losować etykiet testowych). Średnia po 9 komórkach w rodzinie, potem po rodzinach, potem równe wagi trzech domen. Wtórnie opisać wszystkie komórki i domeny, pokrycie, oczekiwany odsetek błędnych działań, |p-q| i regret. Nie traktować 9 komórek jako niezależnych prób ani trzech domen jako losowej populacji. Przy n rodzinach w każdej domenie, niezależnych warunkowo względem zamrożonych reguł źródłowych, 95% przedział Hoeffdinga ma półszerokość sqrt(2 ln(40)/(3n)). Kryterium korzyści: górna granica <0. Brak spełnienia oznacza brak podstaw do przewagi; nawet spełnienie nie oznacza przewagi w każdej komórce. Przedział warunkowy, nie uwzględnia zmienności uczenia.

T03: osobne przestrzenie identyfikatorów i seedów dla źródła kalibracji, źródła wyboru progu i testu, także pomiędzy foldami; niezależna implementacja prawdy symulacyjnej; kontrola zakresu, skończoności, zbieżności kalibratora, braku przecieku, remisów, parowania i normalizacji. Nie wykluczać rodzin na podstawie wyniku; błąd generatora/kalibratora oznacza niepoprawny przebieg, nie selekcję wyników. T04: ustalić liczebności źródłowe i docelowe, precyzję, seed manifest i wersje, bez wglądu w test; osobna autoryzacja przed benchmarkiem T05. Proweniencja: własne hipotetyczne generatory, kod w zakresie licencji repozytorium po jego utworzeniu, bez zewnętrznych korpusów. Status propozycji, nie protokołu zamrożonego; concept/deferred bez zmian. Brak wyników.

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
