# P02-M0: kwalifikacja źródeł i audyt parowania

Data: 2026-12-14. Baza: `92ac0687fb837130c5a729d1232c115d4d6f265f`. Audyt publicznych opisów i metadanych, bez odczytu danych indywidualnych. N lokalne = 0.

| Korpus i źródło | Ocena |
|---|---|
| AMIGOS ([EULA](https://www.eecs.qmul.ac.uk/mmv/datasets/amigos/doc/eula.pdf)) | Opisano EEG i nagrania twarzy oraz oceny prób; podpisana umowa jest wymagana. Brak potwierdzenia uprawnienia właściciela i rzeczywistych zegarów dystrybuowanych plików. Nie kwalifikować. |
| MAHNOB-HCI ([opis](https://doi.org/10.1109/TAFFC.2011.25)) | EEG, kamery, oceny afektu. Aktualne uprawnienia, dostęp do odpowiednich plików i synchronizacja konkretnego wydania niepotwierdzone. Nie kwalifikować. |
| DEAP ([EULA](https://eecs.qmul.ac.uk/mmv/datasets/deap/doc/eula.pdf)) | Nagrania twarzy tylko w podzbiorze; dostęp wymaga weryfikacji warunków. Nie kwalifikować bez potwierdzenia uprawnień i parowania. |
| Emognition ([opis 2022](https://doi.org/10.1038/s41597-022-01262-0)) | EEG Muse 2, cechy twarzy OpenFace i samooceny. Opisano synchronizację urządzeń fizjologicznych; dostęp po EULA. Brak potwierdzonej zgody i parowania zegara twarzy. Rezerwowy kandydat. |
| K-EmoCon ([opis](https://doi.org/10.1038/s41597-020-00630-y), [rekord](https://doi.org/10.5281/zenodo.3931963)) | EEG i wideo, retrospektywne oceny co 5 s; dostęp na wniosek. Dyady wymagają rozłączności par, nie wyłącznie osób. Nie jest najprostszą ścieżką. |
| AFFEC ([rekord wersji](https://doi.org/10.5281/zenodo.19408373), [opis](https://doi.org/10.1109/taffc.2026.3710632), [metadane ITU](https://researcher.itu.dk/p/en/datasets/affec-multimodal-dataset), [toolkit](https://github.com/itubrainlab/AFFEC)) | Preferowany kandydat. Publicznie indeksowany rekord z deklaracją CC0, EEG i cechy mimiki zamiast surowego wideo, osobne oceny odczuwanej i postrzeganej walencji/arousal. Nie jest jeszcze zakwalifikowany na poziomie rzeczywistych zegarów. |

## AFFEC: dowody dokumentacyjne

Według opisu instytucjonalnego EEG: 63 kanały, 256 Hz, odniesienie do lewego płatka ucha, 5632 próby; cechy twarzy: ponad 200 zmiennych, 40 Hz, 5680 prób; adnotacje: 5807 prób, cztery oceny na próbę. Wartości pochodzą z opisu, nie z przeliczenia plików wersji 19408373. Liczebności nie są przecięciem strumieni. Rekord wymienia pliki zdarzeń TSV i globalną definicję `task-fer_events.json`; opis wymienia onset, duration, typ próby i etykiety. To wystarcza do priorytetyzacji AFFEC, ale nominalne częstotliwości nie są dowodem wspólnej osi czasu ani faktycznego offsetu.

Preferować wyłącznie action units oraz EEG; nie wykorzystywać wideo bodźca jako sygnału badanego, osobowości, identyfikatorów, kursora samooceny ani danych z fazy odpowiedzi jako predyktorów. Zmienna główna: numeryczna samoocena odczuwanej walencji, nie walencja bodźca, nie ocena postrzegana. Skala, jednostka, kod braków i ciągłość/porządkowość ocen wymagają sprawdzenia słownika zdarzeń. Jeśli tylko etykiety klas są dostępne, nie uznawać istniejącego estymandu regresyjnego za estymowalny.

## Warunki G0 do sprawdzenia w autoryzowanym środowisku

1. Zweryfikować licencję konkretnego wydania, manifest, sumy kontrolne, dostęp oraz podstawę przetwarzania danych zgodnie z polityką repozytorium. Samo CC0 nie jest zgodą na przetwarzanie danych osobowych.
2. Odczytać publiczne nieosobowe definicje zdarzeń i nagłówki strukturalne. Ustalić jednostki, źródło zegara, start time, offset/drift, mapowanie zdarzeń między EEG i cechami twarzy oraz granice okna bodźca przed odpowiedzią. Nie wymuszać dopasowania na podstawie nominalnych częstotliwości.
3. Po stosownej autoryzacji uzyskać wyłącznie zbiorcze potwierdzenie unikatowości kluczy osoba/sesja/próba, przecięcia modalności i etykiet, braków oraz błędu synchronizacji; ustalić tolerancję przed oceną wyników. Bez praw i potwierdzonych zegarów nie uruchamiać uczenia.
4. Sprawdzić #19 i #20; nie zamykać wspólnych zależności na podstawie opisu jednego korpusu. Nie przenosić nagrań, osobowych manifestów ani surowych sygnałów do Git.

## Status bramek

G0: częściowy dowód dokumentacyjny; dostęp do plików, faktyczne zegary i kwalifikacja par NOT_VERIFIED. G1–G4: NOT_RUN. M0: NOT_VERIFIED. M1–M6: nie rozpoczynać przed spełnieniem zależności. Nie przeprowadzono badań, nie uzyskano zgody ani nie wyliczono wyników. Brak opłat.

Punkt wznowienia: publiczny słownik zdarzeń i metadane synchronizacji AFFEC dla przypiętej wersji, bez pobierania danych uczestników; następnie autoryzowane zbiorcze QA, jeśli wymagane.