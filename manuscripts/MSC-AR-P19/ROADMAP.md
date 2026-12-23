# Roadmap: MSC-AR-P19: Międzykulturowy transfer afektu

Wersja 0.1.2, 2026-12-01. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć równoważność konstruktu i dostęp do danych obu domen. | brak | PARTIAL |
| T02 | Uzgodnić harmonizację etykiet i kierunki transferu; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować adapter danych i kontrolę rozłączności osób; testy. | T02 | BLOCKED |
| T04 | Sprawdzić pokrycie klas i porównywalność bodźców; raport. | T03 | BLOCKED |
| T05 | Wykonać zatwierdzoną walidację zewnętrzną bez dostrajania na testach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić wrażliwość na język i bodźce, bez przypisywania różnic wyłącznie kulturze; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po sprawdzeniu istniejących dowodów i Issues. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 75c158ba7ceb295286144bc74fb063cdcc350c5d. Wybrano dwukierunkowy transfer ridge ze sparowaną różnicą MSE na tych samych uczestnikach domeny docelowej wobec modelu uczonego lokalnie. Brak równoważności konstruktu lub danych obu krajów oznacza NOT_ESTIMABLE; nie przypisywać różnic przyczynowo kulturze. Nowa rekrutacja wyłącznie po odrębnej zgodzie. Punkt odniesienia: Putnick and Bornstein (2016), https://pubmed.ncbi.nlm.nih.gov/27942093/. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.

## T01: kwalifikacja źródeł i odrębności (2026-12-14, PARTIAL)

Baza `e4ef6b4528ab83d08100f9d5265f6a76259ed114`. Przegląd ukierunkowany metadanych i publikacji (bez pobierania danych uczestników; zapytania: Sri Lanka/Poland, valence/arousal, self-report, affective pictures, emotion dataset, intercultural affect recognition). Nie jest to przegląd systematyczny ani dowód nieistnienia korpusu.

| Źródło | Dowód i ograniczenie | Kwalifikacja do estymandu T01 |
| --- | --- | --- |
| [NAPS, Marchewka i in. (2014)](https://doi.org/10.3758/s13428-013-0379-1), [warunki dostępu](https://lobi.nencki.edu.pl/research/8/), [opis próby](https://pmc.ncbi.nlm.nih.gov/articles/PMC12308228/) | 1356 obrazów; 204 oceniających, w tym 123 Polaków. Oceny walencji bodźca; dostęp naukowy na wniosek. Nie potwierdzono indywidualnych rekordów z identyfikatorem osoby, narodowością, wspólnymi cechami ani prawa użycia w tym projekcie. | Warunkowy kandydat PL; normy zagregowane nie wystarczą. |
| [Riegel i in. (2017)](https://doi.org/10.3389/fpsyg.2017.00274) | 170 wspólnych obrazów, 39 Europejczyków i 40 Irańczyków, anglojęzyczna procedura i zmodyfikowana skala SAM; znaczenie treści bodźców. | Precedens metodologiczny, nie domena Sri Lanki. |
| [Dissanayake i in. (2020)](https://doi.org/10.4038/ouslj.v15i1.7455) | 54 osoby ze Sri Lanki, kwestionariusz częstości i ekspresji emocji w kontekstach społecznych. Licencja artykułu nie potwierdza praw do danych. | Inny konstrukt niż walencja konkretnej próby. |
| [Pathirana i in. (2024), sekcja 3.2](https://www.researchgate.net/publication/384090054_A_Reinforcement_Learning-Based_Approach_for_Promoting_Mental_Health_Using_Multimodal_Emotion_Recognition) | Ekspresje aktorów, wypowiedzi odgrywające emocje, pięć kategorii; DASS-21 jako odrębny wynik. | Brak porównywalnego samoopisu walencji i potwierdzonych praw. |
| [EmoTa, karta zbioru](https://huggingface.co/datasets/aaivu-labs/EmoTa) | 936 wypowiedzi, 22 osoby, pięć kategorii emocji, dostęp po akceptacji licencji. | Nie zastępować ciągłej walencji kategoriami ani nie przyjmować warunków dostępu bez uprawnienia. |
| [Mathur i in. (2022), preprint](https://arxiv.org/abs/2208.00344) | Międzykulturowe rozpoznawanie afektu w sześciu kulturach; porównuje modele wewnątrz- i międzykulturowe. Transfer sam w sobie nie jest nowym problemem. | Precedens obliczeniowy; brak dowodu kwalifikacji pary PL–LK do samoopisu. |

Rozstrzygnięcie: wartość warunkowa polega na osobniczo sparowanej różnicy błędu prognozowania wspólnego celu w dwóch kierunkach, nie na samej zmianie kraju. Ocena przyjemności bodźca, własny stan emocjonalny, obserwowana ekspresja i kategoria odgrywanej emocji nie są zamienne. NAPS może być kandydatem wyłącznie po dopasowaniu konstruktu do protokołu, nie jako domyślny samoopis stanu. Nie mapować kategorii na liczby i nie harmonizować skali przez standaryzację na danych testowych. Pierwotny protokół XR-IDEA-13: UNAVAILABLE (wyszukiwanie identyfikatora w arc-xr bez trafień, odczyt rejestru config/papers-v2.json zwrócił 404); odrębność względem pierwotnego protokołu niepotwierdzona. Rejestr zależności arc-ai nie zawiera wpisów dataset, co nie dowodzi braku danych poza repozytorium.

Decyzja dla obecnego materiału: NO-GO dla uruchomienia benchmarku; estymand NOT_ESTIMABLE przy obecnych dowodach. T01 pozostaje PARTIAL; T02 nie rozpoczynać. Warunek wznowienia: udokumentowane uprawnienia do obu domen, metadane uczestnik–próba–bodziec, zgodne znaczenie i kotwice skali, wspólne obserwowalne cechy oraz niezależność kohort i źródłowy protokół; w razie ich braku utrzymać deferred. Nie wymagano nowej rekrutacji, nie pobierano danych, nie wykonano analiz empirycznych i nie zamrożono protokołu.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; kwalifikacja źródeł i porównywalność bodźców, walidacja bez dostrajania na testach, bez wnioskowania wyłącznie o kulturze. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
