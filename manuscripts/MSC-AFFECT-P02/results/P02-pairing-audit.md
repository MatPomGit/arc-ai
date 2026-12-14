# P02-M0: kwalifikacja źródeł i audyt parowania

Data: 2026-12-14. Baza: `92ac0687fb837130c5a729d1232c115d4d6f265f`. Audyt publicznych opisów i metadanych, bez odczytu danych indywidualnych. N lokalne = 0.

| Korpus i źródło | Ocena |
|---|---|
| AMIGOS ([EULA](https://www.eecs.qmul.ac.uk/mmv/datasets/amigos/doc/eula.pdf)) | Opisano EEG i nagrania twarzy oraz oceny prób; podpisana umowa jest wymagana. Brak potwierdzenia uprawnienia właściciela i rzeczywistych zegarów dystrybuowanych plików. Nie kwalifikować. |
| MAHNOB-HCI ([opis](https://doi.org/10.1109/TAFFC.2011.25)) | EEG, kamery, oceny afektu. Aktualne uprawnienia, dostęp do odpowiednich plików i synchronizacja konkretnego wydania niepotwierdzone. Nie kwalifikować. |
| DEAP ([EULA](https://eecs.qmul.ac.uk/mmv/datasets/deap/doc/eula.pdf)) | Nagrania twarzy tylko w podzbiorze; dostęp wymaga weryfikacji warunków. Nie kwalifikować bez potwierdzenia uprawnień i parowania. |
| Emognition ([opis 2022](https://doi.org/10.1038/s41597-022-01262-0)) | EEG Muse 2, cechy twarzy OpenFace i samooceny. Opisano synchronizację urządzeń fizjologicznych; dostęp po EULA. Brak potwierdzonej zgody i parowania zegara twarzy. Rezerwowy kandydat. |
| K-EmoCon ([opis](https://doi.org/10.1038/s41597-020-00630-y), [rekord](https://doi.org/10.5281/zenodo.3931963)) | EEG i wideo, retrospektywne oceny co 5 s; dostęp na wniosek. Dyady wymagają rozłączności par, nie wyłącznie osób. Nie jest najprostszą ścieżką. |
| AFFEC ([rekord wersji](https://doi.org/10.5281/zenodo.19408373), [opis](https://doi.org/10.1109/taffc.2026.3710632), [metadane ITU](https://researcher.itu.dk/p/en/datasets/affec-multimodal-dataset), [toolkit](https://github.com/itubrainlab/AFFEC)) | Preferowany kandydat. Publicznie indeksowany rekord z rozbieżnością licencji (opis CC0, formalne Rights CC BY 4.0), EEG i cechy mimiki zamiast surowego wideo, osobne oceny odczuwanej i postrzeganej walencji/arousal. Nie jest jeszcze zakwalifikowany na poziomie rzeczywistych zegarów. |

## AFFEC: dowody dokumentacyjne

Według opisu instytucjonalnego EEG: 63 kanały, 256 Hz, odniesienie do lewego płatka ucha, 5632 próby; cechy twarzy: ponad 200 zmiennych, 40 Hz, 5680 prób; adnotacje: 5807 prób, cztery oceny na próbę. Wartości pochodzą z opisu, nie z przeliczenia plików wersji 19408373. Liczebności nie są przecięciem strumieni. Rekord wymienia pliki zdarzeń TSV i globalną definicję `task-fer_events.json`; opis wymienia onset, duration, typ próby i etykiety. To wystarcza do priorytetyzacji AFFEC, ale nominalne częstotliwości nie są dowodem wspólnej osi czasu ani faktycznego offsetu.

Preferować wyłącznie action units oraz EEG; nie wykorzystywać wideo bodźca jako sygnału badanego, osobowości, identyfikatorów, kursora samooceny ani danych z fazy odpowiedzi jako predyktorów. Zmienna główna: numeryczna samoocena odczuwanej walencji, nie walencja bodźca, nie ocena postrzegana. Skala, jednostka, kod braków i ciągłość/porządkowość ocen wymagają sprawdzenia słownika zdarzeń. Jeśli tylko etykiety klas są dostępne, nie uznawać istniejącego estymandu regresyjnego za estymowalny.

## Warunki G0 do sprawdzenia w autoryzowanym środowisku

1. Zweryfikować licencję konkretnego wydania, manifest, sumy kontrolne, dostęp oraz podstawę przetwarzania danych zgodnie z polityką repozytorium. Sama licencja nie jest zgodą na przetwarzanie danych osobowych.
2. Odczytać publiczne nieosobowe definicje zdarzeń i nagłówki strukturalne. Ustalić jednostki, źródło zegara, start time, offset/drift, mapowanie zdarzeń między EEG i cechami twarzy oraz granice okna bodźca przed odpowiedzią. Nie wymuszać dopasowania na podstawie nominalnych częstotliwości.
3. Po stosownej autoryzacji uzyskać wyłącznie zbiorcze potwierdzenie unikatowości kluczy osoba/sesja/próba, przecięcia modalności i etykiet, braków oraz błędu synchronizacji; ustalić tolerancję przed oceną wyników. Bez praw i potwierdzonych zegarów nie uruchamiać uczenia.
4. Sprawdzić #19 i #20; nie zamykać wspólnych zależności na podstawie opisu jednego korpusu. Nie przenosić nagrań, osobowych manifestów ani surowych sygnałów do Git.

## Status bramek

G0: częściowy dowód dokumentacyjny; dostęp do plików, faktyczne zegary i kwalifikacja par NOT_VERIFIED. G1–G4: NOT_RUN. M0: NOT_VERIFIED. M1–M6: nie rozpoczynać przed spełnieniem zależności. Nie przeprowadzono badań, nie uzyskano zgody ani nie wyliczono wyników. Brak opłat.

Punkt wznowienia: po uzyskaniu odpowiedniej autoryzacji lub z istniejącego uprawnionego środowiska uzyskać zbiorcze QA rzeczywistych zegarów, par i jakości; wykorzystać publiczne słowniki, jeżeli staną się dostępne. Nie ponawiać nieskutecznych odczytów bez zmiany warunków.

## Uzupełnienie 2026-12-14: rekord v2 i kontrakt parowania

Odczytano indeksowaną treść [Zenodo v2](https://zenodo.org/records/19408373) oraz publiczne źródła devkit [AFFEC, commit 89a29542940ed9c1372dc342e9f8da3a38804455](https://github.com/itubrainlab/AFFEC/commit/89a29542940ed9c1372dc342e9f8da3a38804455). Nie pobrano archiwów ani indywidualnych obserwacji. Nie uruchomiono kodu autorów.

### Metadane wydania

| Artefakt | Rozmiar z rekordu | MD5 deklarowane przez Zenodo |
|---|---:|---|
| task-fer_events.json | 804 B | 1bdea34ad0a623579776b558a0435077 |
| task-fer_beh.json | 1,4 kB | 5fa359935e9a438a1f2641afbfce6659 |
| eeg.zip | 10,3 GB | 737f8274855b3cb3391cb048685e54ef |
| videostream.zip | 8,9 GB | b7efc90ca02bc4e571fa90fe2634f0f4 |
| core.zip | 5,6 MB | 7157e9bedacf58f42692688fb20b57b1 |

To wartości deklarowane, nie obliczone. Bezpośrednie odczyty obu globalnych JSON (adres pliku, preview, API) zakończyły się niedostępnością; zawartość słowników i kody braków: UNAVAILABLE. Rekord utworzono 2026-04-03. Pole Rights wskazuje CC BY 4.0, opis CC0; devkit również opisuje CC0. Do wyjaśnienia przyjąć ostrożnie atrybucję zgodną z CC BY 4.0 i nie traktować jej jako podstawy przetwarzania danych osobowych. Skrypt [download_data.py](https://github.com/itubrainlab/AFFEC/blob/89a29542940ed9c1372dc342e9f8da3a38804455/scripts/download_data.py) przypina rekord 14794876, nie 19408373, i pobiera wszystkie pliki. Nie używać go bez zmiany przypięcia i zakresu; nie uruchamiać teraz.

### Etykieta i oś czasu

- [Preprint autorów, sekcje 3.3, 3.6 i 5.1](https://arxiv.org/abs/2504.18969) opisuje 9-stopniową skalę Likerta walencji (1 negatywna, 9 pozytywna), pomiar po bodźcu i epokę EEG 3 s od początku prezentacji w ich analizie. Oryginalny wynik jest porządkową oceną numeryczną, nie dowodem skali interwałowej. Regresja MSE ma sens jako strata predykcji zakodowanej oceny, przy jawnym założeniu równych kosztów kwadratowych w jednostkach punktów; nie jako pomiar ciągłego afektu. Nie stosować dyskretyzacji do trzech klas ani progów z pełnej próby.
- [config.py](https://github.com/itubrainlab/AFFEC/blob/89a29542940ed9c1372dc342e9f8da3a38804455/affec/utils/config.py) opisuje felt_valence jako ocenę 1–9, a [loader.py](https://github.com/itubrainlab/AFFEC/blob/89a29542940ed9c1372dc342e9f8da3a38804455/affec/data/loader.py) mapuje na nią kolumnę `f_emotion_v` z beh.tsv. To dowód kontraktu kodu autorów, nie odczyt wartości plików v2.
- [BIDS, physiological recordings](https://bids-specification.readthedocs.io/en/stable/modality-specific-files/physiological-recordings.html) definiuje częstotliwość w Hz i StartTime względem początku odpowiedniego zapisu neuronalnego w sekundach. Oczekiwany model czasu t = StartTime + i/fs (przy regularnym próbkowaniu) jest warunkowy; rzeczywiste wartości StartTime, jednostki onset/timestamp, wspólny zegar, latencja kamery i dryf AFFEC nie zostały potwierdzone. Nie przypisywać standardowi dowodu zgodności zbioru.

### Ryzyka stwierdzone w kodzie devkit

Loader w load_au_data wybiera onset lub timestamp, następnie odejmuje pierwszy czas strumienia. Nie weryfikuje przy tym wspólnej epoki z EEG. W merge_trial_data wykorzystuje flag=video, a w razie braku dopuszcza dowolny event; uzupełnia brak duration wartością 3 s, iteruje po unikatowych stim_file i bierze pierwszy pasujący event oraz pierwszą ocenę. Nie potwierdza relacji jeden-do-jednego dla powtórzonych bodźców; funkcja nie łączy EEG. Tych zachowań nie przenosić do P02. Nie są dowodem, że rzeczywiste dane są błędne, lecz wskazują konieczne testy.

[README devkit, changelog v2](https://github.com/itubrainlab/AFFEC/blob/89a29542940ed9c1372dc342e9f8da3a38804455/data/raw/README.md) potwierdza korektę 91 sidecarów w 24 osobach, w tym 22 plików z zastępczym schematem (TSV z trzema polami, narzucony schemat 715 kolumn). Zmieniono tylko metadane, nie dane TSV.GZ. Nie kwalifikować zastępczo naprawionych przebiegów jako poprawnych bez potwierdzenia rzeczywistej obecności AU; ewentualnie wykluczyć z czystego sparowanego zbioru przed wstrzykiwaniem awarii. Nie publikować identyfikatorów.

### Minimalny kontrakt QA (do zatwierdzenia przed benchmarkiem)

1. Parować na (osoba, run, trial), używając stim_file wyłącznie jako kontroli zgodności; jeżeli trial nie występuje w zdarzeniach, wymagać udowodnionej bijekcji (osoba, run, stim_file) i unikatowego video-event. Nie zgadywać według kolejności; odrzucać duplikaty, braki i niejednoznaczność z licznikami.
2. Wymagać skończonych onset i dodatniego duration, mapowania EEG i AU na wspólną oś, okna przed fazą oceny, poprawnej liczby kolumn, obecności wymaganych AU, monotoniczności czasu i jakości. Nie zerować niezależnie zegarów bez dowodu wspólnego początku; nie imputować czasu 3 s w razie braku duration. Na wspólnej osi preferować przedział półotwarty [onset, onset+duration), zgodnie z rzeczywistą długością bodźca.
3. Po autoryzacji zwrócić wyłącznie agregaty: liczba unikatowych prób obu strumieni i etykiet, przecięcie, duplikaty, braki, rozkład rozbieżności zegarów i pokrycia okna, odrzucone naprawy schematu oraz liczba kwalifikowalnych osób. Tolerancję offsetu związać z najmniejszym planowanym opóźnieniem i ustalić przed odczytem wyników. Nie deklarować wartości niezmierzonych.

Status: potwierdzono nazwy i zakres etykiety na poziomie dokumentacji/kodu, konwencję czasu BIDS oraz manifest wydania. Faktyczny słownik, jednostki czasu w konkretnym zbiorze, synchronizacja, bijekcja i prawa przetwarzania niepotwierdzone. G0 NOT_VERIFIED, M0 pozostaje otwarte; G1–G4 NOT_RUN. Nie rozpoczęto badań.