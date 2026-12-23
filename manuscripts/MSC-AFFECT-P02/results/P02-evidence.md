# P02-M0: przegląd wkładu i dowodów

Data: 2026-12-14. Baza: `92ac0687fb837130c5a729d1232c115d4d6f265f`. Właściciel naukowy: Mateusz Pomianek.
Zakres: wyłącznie publiczne opisy, metadane i literatura. Ukierunkowany przegląd, nie przegląd systematyczny. Nie pobrano nagrań, EEG ani danych uczestników; nie uruchomiono eksperymentu.

## Ekstrakcja metodologiczna 2022–2026

| Źródło | Podejście i znaczenie dla P02 |
|---|---|
| Shah i in. (2022), [Selective Regression under Fairness Criteria](https://proceedings.mlr.press/v162/shah22a.html), ICML | Selektywna regresja może obniżyć błąd na zaakceptowanych przypadkach, jednocześnie pogarszając wynik podgrup. P02 powinien raportować pokrycie i błąd z uwzględnieniem wszystkich prób, nie tylko zaakceptowanych. |
| [Adjusting regression models for conditional uncertainty calibration](https://doi.org/10.1007/s10994-024-06627-7) (2024) | Kalibracja warunkowa jest odrębna od marginalnego pokrycia. Nie należy twierdzić, że proste wagi jakości gwarantują kalibrację warunkową. |
| Seikavandi i in. (2026), [AFFEC](https://doi.org/10.1109/taffc.2026.3710632), [preprint 2025](https://arxiv.org/abs/2504.18969) | Udokumentowano wielomodalne cechy i klasyfikacyjne modele bazowe dla odczuwanego i postrzeganego afektu. P02 nie powtarza zadania klasyfikacji: proponuje ocenę regresji przy sparowanych awariach sensorów. |
| [Joint learning across multi-source datasets for multi-modal emotion recognition under missing modalities](https://doi.org/10.1093/jcde/qwag005) (2026) | Uczenie między korpusami oraz rekonstrukcja EEG z dostępnych cech okulometrycznych. Brak modalności nie jest nowym problemem; rekonstrukcja stanowi alternatywę, ale wymaga większej złożoności i innych założeń. |
| [A Survey on Multimodal Emotion Recognition: Methods, Datasets, and Future Directions](https://doi.org/10.32604/cmc.2026.076411) (2026) | Przegląd fuzji i ograniczeń jakości, synchronizacji oraz brakujących wejść. Uzasadnia rozdzielenie zaniku, opóźnienia i degradacji, nie potwierdza przewagi konkretnego algorytmu. |
| [Conformalized selective regression](https://doi.org/10.1007/s44248-026-00113-2) (2026) | Metody konforemne dostarczają alternatywnego podejścia do selektywnej regresji i krzywych ryzyko–pokrycie. P02 nie deklaruje gwarancji konforemnych; nie są konieczne do podstawowego kontrastu MSE. |

## Decyzja o wkładzie

Warunkowo uzasadniony przyrost wiedzy jako kontrolowana analiza ograniczeń i użyteczności prostych modeli, nie jako pierwsza fuzja odporna na braki ani nowy algorytm głębokiego uczenia. Zachować wcześniejsze rozstrzygnięcie: ridge dla EEG i cech mimiki, wspólne predykcje bazowe, fuzja równo ważona vs fuzja z wagami jakości; oddzielna kalibracja na osobach spoza treningu i testu. W przypadku odmowy stosować średnią treningową w głównym estymandzie. Przy równych wagach uwzględniać dostępne modalności i ten sam fallback przy braku obu, aby porównanie nie przypisywało samemu maskowaniu efektu wag. Krzywe ryzyko–pokrycie i kalibracja pozostają wtórne. Nie deklarować przewagi, nowości bezwzględnej ani klinicznej przydatności.

Najkrótsza ścieżka: pojedynczy kwalifikowalny korpus, jeden główny cel (odczuwana walencja), jedna predykcja na próbę, jednakowy zbiór prób dla metod. Efekty między korpusami i attention są opcjonalne. Konkretna kwalifikacja danych: [audyt parowania](P02-pairing-audit.md). Nie zamrażać protokołu, dopóki G0 i zależności #19/#20 nie zostaną spełnione.

## Ograniczenia

Przegląd celowany, bez wyczerpującej kwerendy baz bibliograficznych, pełnych replikacji ani pomiarów. Źródła zweryfikowano na poziomie dostępnych opisów publikacji. Nie ustalono wyników P02, mocy ani liczebności efektywnego sparowanego zbioru.

## Uzupełnienie 2026-12-23: pełne teksty i rozwinięcie metody

Baza `943c5c8ace083391d4ee1ef1272eca69313f83ef`. Sprawdzono rzeczywistą treść pięciu pozycji użytych w [manuskrypcie 0.1.2](../main.tex), a nie wyłącznie rekordy DOI:

| Źródło pełnotekstowe i lokalizator | Wniosek ograniczony do metody |
|---|---|
| [Baltrušaitis i in.](https://arxiv.org/pdf/1705.09406), s. 1–2, DOI 10.1109/TPAMI.2018.2798607 | Rozdzielenie reprezentacji, alignment i fusion; zgodność czasowa nie wynika z fuzji. |
| [Neverova i in.](https://arxiv.org/pdf/1501.00102), abstrakt i §1, DOI 10.1109/TPAMI.2015.2461544 | Losowy dropout modalności w uczeniu rozpoznawania gestów; nie dowodzi kalibracji błędu opóźnionych strumieni. |
| [Shah i in.](https://proceedings.mlr.press/v162/shah22a/shah22a.pdf), §1 i §3 | Selektywne ryzyko należy rozpatrywać z pokryciem; średni błąd nie gwarantuje poprawy w podgrupie. |
| [AFFEC, preprint v2](https://arxiv.org/html/2504.18969v2), §3.3–3.7, §9 | Odrębne oceny felt/perceived na skali 1–9 i klasyfikacyjny baseline z innym zestawem modalności; nie potwierdza rzeczywistego parowania wydania. |
| [Li i in. 2026](https://doi.org/10.1093/jcde/qwag005), §1–2 | Rekonstrukcja EEG z cech okulometrycznych i uczenie między korpusami; proponowany P02 bada prostszą, sparowaną regresję z obserwowalnym stanem jakości. |

Zależność kwadratowej straty od wagi wyprowadzono analitycznie. Python (Fraction, 101 wag od 0 do 1 w każdym z czterech przypadków) potwierdził 404/404 równości rozwinięcia i przykłady 2,5; 0,9; 7,3 punktu². Nie jest to benchmark sensorów, populacji ani potwierdzenie H1. Opisano kalibrację bez informacji o syntetycznym typie awarii, wspólną maskę dostępności i estymand obejmujący odmowy. G0, M0 i M1 pozostają niezaliczone; nie pobierano danych osób, nie trenowano modelu, nie zmieniono statusu ani zamrożenia protokołu.
