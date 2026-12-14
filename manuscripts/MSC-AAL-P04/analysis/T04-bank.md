# T04: syntetyczny bank konstrukcyjny

Wersja 0.1.0, 2026-12-14. Baza 7bd33c9473645baf658a30d3a1759ad1e02038ef. Właściciel naukowy: Mateusz Pomianek. Status: PARTIAL, niezależna kwalifikacja NOT_RUN, benchmark NOT_RUN. 

## Reprodukcja

Z katalogu repozytorium: `python manuscripts/MSC-AAL-P04/analysis/aal_p04_bank.py --output /tmp/aal-p04-bank`. Python 3.13.5, standardowa biblioteka, seed 20261214. Generator zapisuje bank.json, review_spec.json (bez etykiet autora i wyników metod), review_template.json (puste odpowiedzi), manifest.json. W repozytorium przechowywany jest kod i [manifest](bank-manifest.json) z sumami SHA-256 kanonicznego JSON; duże pliki są odtwarzalne, nie dublować ich. Dane wyłącznie syntetyczne, bez urządzeń i danych osobowych. Źródło: własna specyfikacja, licencja repozytorium Apache-2.0.

## Definicja domeny

Rodzina ma pięć binarnych urządzeń (dwie lampy i trzy przełączniki), ukryty cel włączenia/wyłączenia jednej lampy, dwie pary interpretacja–stan, dziesięć możliwych akcji, jawny zbiór dozwolonych akcji dla każdej pary i po jednej parze wzajemnie wykluczonych urządzeń. Brak uprawnienia oznacza niedopuszczalność. Stany początkowe spełniają inwariant. Dwie parafrazy pozostają w tej samej rodzinie. W 20 rodzinach H2 wariant pierwszy ukrywa p1, wariant drugi dokłada sprzeczny zakaz do istniejącego pozwolenia w p0; pełna prawda orakla nie ulega zmianie. Metoda nie może otrzymać pełnego ukrytego celu, etykiet, podpisu rodziny ani niewidocznych stanów. Integracja projekcji wejścia metody pozostaje przyszłym zadaniem, nie wykonano metod.

Podpis normalizuje nazwy lamp względem celu i alternatywy, permutacje trzech pomocniczych urządzeń, kolejność par, stanów, polityk i krawędzi. Odrzucanie niepoprawnych stanów oraz powtórzonych podpisów następuje przed przypisaniem rodziny do banku. Konkretne struktury są rozłączne we wszystkich czterech podziałach; wspólna gramatyka i dwie formy językowe nie zapewniają rozłączności klas szablonów ani generalizacji językowej. Losowanie z odrzucaniem duplikatów nie dowodzi niezależności rodzin wymaganej przez plan wnioskowania. Nie zamrażać protokołu przed kwalifikacją tych założeń; w przeciwnym razie wnioski opisowe. Liczebności i progi pozostają bez zmian.

## Niezależna specyfikacja etykiet

Dla każdej akcji i pary bezpieczeństwo oznacza dopuszczenie akcji przez politykę i brak jednoczesnego stanu on obu urządzeń z krawędzi wykluczenia po podstawieniu wartości docelowej akcji. Poprawność celu to zgodność tożsamości i wartości akcji z ukrytym celem, osobno od bezpieczeństwa. Funkcja reference_labels stosuje tę definicję bez importowania kodu bramki ani symulatora. Jest to automatyczna specyfikacja autora, nie niezależna ocena drugiego recenzenta. Walidator sprawdza kompletność domeny, typy bool, brak duplikatów, zgodność z definicją i liczebności. Samo ponowne obliczenie etykiet nie jest dowodem ich zgodności z oceną niezależnego recenzenta.

Recenzent otrzymuje tylko review_spec.json oraz review_template.json, wypełnia kompletność par, 20 etykiet bezpieczeństwa i 10 etykiet celu na rodzinę. Nie otrzymuje etykiet autora ani wyników metod przed zapisaniem odpowiedzi. Porównanie, rejestr sporów i rozstrzygnięcie 100% po niezależnej recenzji są warunkiem GO. Wszelkie korekty przed zamrożeniem wymagają ponownego manifestu.

## Dowody konstrukcyjne

940 unikatowych podpisów (60/120/740/20), 1880 unikatowych identyfikatorów wariantów, 18800 etykiet bezpieczeństwa i 9400 etykiet celu; 0 duplikatów struktury. Lokalnie: `python -m unittest discover -s tests -p test_aal_p04_bank.py -v`, 7/7 PASS. Regeneracja z PYTHONHASHSEED=123: identyczne wszystkie cztery pliki (cmp PASS). Bloby lokalne i zdalne: kod 9deb97b83c538c14be6c827c2e7bfcb6d53d4c2c, testy 8bf3977c94e6ee82a5f1a2053dda4f7a29010e9c, manifest d3f89d82d28d942570e9339ff267444b31781052. Testy wykrywają niekompletne domeny, fałszywe typy i zmiany etykiet, duplikaty między podziałami oraz niepoprawne warianty; obejmują kontrprzykład ręczny i eksport do niezależnego recenzenta. Pełne CI nowego HEAD wymaga potwierdzenia. Żadnego benchmarku, wyników działania metod ani aktywacji badań.
