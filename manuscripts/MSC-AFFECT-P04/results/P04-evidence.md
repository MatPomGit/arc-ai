# P04-M0: kwalifikacja literatury, danych i granicy prywatności

Wersja 0.1.1, 2026-12-14. Baza: 92ac0687fb837130c5a729d1232c115d4d6f265f. Właściciel naukowy: Mateusz Pomianek (MatPomGit). Stan: PARTIAL; przegląd celowany dokumentacji i literatury, bez dostępu do danych twarzy, bez pomiarów i bez zgody na benchmark.

## 1. Odrębność i wkład

| Źródło (odczyt 2026-12-14) | Ustalenie | Implikacja dla P04 |
| --- | --- | --- |
| [Facial identity protection using deep learning technologies: an application in affective computing (2022)](https://doi.org/10.1007/s43681-022-00215-y) | Porównanie lokalnej ekstrakcji AU, odrzucania obrazów i uczenia federacyjnego dla predykcji VA na RECOLA. | Samo lokalne odrzucanie pikseli nie jest nowością. P04 estymuje AU jako cel, nie VA z AU; obie ścieżki bez retencji i transferu, wspólne osoby testowe i analiza kosztu reprezentacji. |
| [OpenFace 2.0 (2018)](https://ieeexplore.ieee.org/document/8373812/) | Istniejące narzędzie do detekcji landmarków i AU. | Detekcja nie jest wkładem; OpenFace jest punktem odniesienia, nie niezależną etykietą FACS. [Warunki kodu](https://github.com/TadasBaltrusaitis/OpenFace/blob/master/Copyright.txt) nie zastępują osobnej kwalifikacji wag. |
| [10th ABAW, CVPR 2026](https://affective-behavior-analysis-in-the-wild.github.io/10th/) | W zadaniu AU stosuje się średnią F1 dla 12 AU i obrazowy model VGGFACE; organizator podaje F1=0,39 dla walidacji. | Wynik zewnętrzny, nie wynik P04 i nie bezpośredni komparator przy innym podziale. Model P04 musi mieć udokumentowane prawa do kodu i wag. |
| [Barrett i in. (2019)](https://doi.org/10.1177/1529100619832930) | Ruchy twarzy nie wystarczają do jednoznacznego wnioskowania o emocjach. | Cel ograniczyć do obserwowalnych AU, bez klasyfikacji stanów psychicznych. |
| [Liu, Huang i Liang (2026)](https://doi.org/10.1016/j.cviu.2026.104769) | Praca nad anonimizacją geometryczną rozpatruje resztkowe informacje o tożsamości w ekspresji. | Landmarki i cechy pochodne traktować jako potencjalnie identyfikowalne. Nie testować identyfikacji osób w P04. |

Wkład warunkowy: sparowane oszacowanie różnicy macro-F1 między regresją logistyczną na ulotnej geometrii a kompaktowym klasyfikatorem obrazu przy identycznym kontrakcie retencji, z niezależnym audytem technicznym oraz pomiarem kosztu obliczeniowego. Jest to porównanie/rozszerzenie metod, nie twierdzenie o pierwszym rozwiązaniu prywatności. Przegląd celowany, nie systematyczny ani wyczerpujący. Brak danych do twierdzenia o przewadze.

## 2. Kwalifikacja danych

| Zbiór i dokumentacja pierwotna | Etykiety i materiał | Dostęp i decyzja |
| --- | --- | --- |
| [Aff-Wild2](https://ibug.doc.ic.ac.uk/resources/aff-wild2/); [procedura EULA](https://www.ibug.doc.ic.ac.uk/resources/iccv-2021-2nd-abaw/); [ABAW 2026](https://affective-behavior-analysis-in-the-wild.github.io/10th/) | Wideo, AU1/2/4/6/7/10/12/15/23/24/25/26, adnotacje na poziomie klatki. | Pierwszy wybór warunkowy. Wymaga udokumentowanej zgody/EULA, określenia wydania, prawa do lokalnego przetwarzania i pochodnych, dostępu do etykiet testowych i sprawdzalnej rozłączności osób (także gdy osoba występuje w kilku klipach). Podział według plików nie wystarcza. Nie pobrano danych ani EULA; uprawnienia do pochodnych i retencji UNAVAILABLE. |
| [AFEW-VA](https://ibug.doc.ic.ac.uk/resources/afew-va-database/), [Kossaifi i in. (2017)](https://doi.org/10.1016/j.imavis.2017.02.001) | 600 klipów filmowych, VA i 68 punktów twarzy; dokumentacja nie dostarcza referencyjnych AU. | EXCLUDED dla pierwotnego estymandu. Udostępnienie do celów badawczych nie oznacza swobodnej redystrybucji. Nie zastępować etykiet AU wyjściem detektora ani VA. |
| [DISFA](https://mohammadmahoor.com/pages/databases/disfa/) | 27 dorosłych, nagrania stereo, intensywność AU 0–5 oceniana przez ekspertów FACS, 66 punktów twarzy. | Warunkowa alternatywa laboratoryjna, wymaga umowy, weryfikacji konkretnych AU, niezależnych osób i prawa do pochodnych. Próg aktywacji ustalić przed testem. Nie utożsamiać wyników z naturalistycznym RGB. |

Decyzja KISS: jeden kwalifikowany korpus do głównego porównania; nie łączyć zbiorów o różnych etykietach. Aff-Wild2 preferowany, DISFA wyłącznie po osobnej kwalifikacji i zawężeniu twierdzenia do laboratoryjnej domeny. Nie kwalifikowano żadnego korpusu do uruchomienia. Model obrazu oraz ekstraktor landmarków nie mają jeszcze potwierdzonych licencji konkretnych artefaktów. Należy udokumentować prawa także dla wytrenowanych wag i dozwolonych agregatów. Nie pobierano surowego wideo ani danych biometrycznych.

## 3. Model zagrożeń (projekt, nie wynik audytu)

Granica zaufania: lokalny proces, ulotny bufor wejściowy, ekstraktor lub klasyfikator, zagregowane metryki. Zewnętrzny zbiór referencyjny jest osobnym autoryzowanym źródłem poza Git; brak retencji dotyczy ścieżki wykonania, nie istnienia źródłowego korpusu. Zaufany system operacyjny i brak uprzywilejowanego napastnika to założenia, nie gwarancja.

| Zagrożenie | Minimalna kontrola | Kryterium przyszłego testu syntetycznego |
| --- | --- | --- |
| Zapis pikseli przez debug, snapshot, cache, pliki tymczasowe | Brak funkcji zapisu klatek, jawna lista dozwolonych metryk | Znacznik syntetycznego obrazu nie pojawia się w kontrolowanych plikach, logach i stdout; brak niedozwolonych operacji zapisu. |
| Wyjście danych do sieci lub telemetrii | Lokalna inferencja offline, bez SDK chmurowego | Odmowa lub brak nieoczekiwanych prób połączeń w izolacji. |
| Nadmierna retencja landmarków, embeddingów i trajektorii | Bufor ograniczony czasem i rozmiarem, bez zapisu i eksportu, czyszczenie referencji po błędzie | Po przekroczeniu TTL i błędach brak dostępnych rekordów w kontrolowanej kolejce; nie deklarować fizycznego wymazania RAM. |
| Wycieki przy awarii, swap, core dump lub debugger | Wyłączone zrzuty, kontrola swap i ustawień procesu w kwalifikowanym środowisku | Sprawdzenie konfiguracji i artefaktów po kontrolowanej awarii; nie ekstrapolować do wszystkich systemów. |
| Reidentyfikacja z geometrii, embeddingów lub czasu | Brak trwałego ID, nie eksportować wektorów ani indywidualnych przebiegów, tylko zatwierdzone agregaty | Walidacja schematu wyjścia, brak cech osobowych; nie jest to dowód anonimowości. |

Ograniczenia: aktywny uprzywilejowany odczyt pamięci, sterowniki, fizyczny dostęp i źródłowy magazyn nie są objęte dowodem braku retencji w procesie. Bez formalnej gwarancji anonimowości, prywatności różnicowej lub odporności na wszystkie ataki. Obie ścieżki porównawcze podlegają temu samemu kontraktowi.

## 4. Stan odbioru

Przegląd literatury, publicznej dokumentacji źródeł i wstępny model zagrożeń zapisano. M0 pozostaje PARTIAL; brak kwalifikacji praw i niezależności osób dla konkretnego wydania, zamrożenia protokołu, testów implementacji i zatwierdzenia właściwych bramek. G0–G4: NOT_VERIFIED; nie wykonano benchmarku ani pomiarów. Następne: potwierdzenie praw, dostępnych etykiet i podziału bez odczytu danych osobowych; wybór dopuszczalnych artefaktów modelu, walidacja techniczna i odbiór M0. Jeżeli dane wymagają nowej zgody, odroczyć benchmark. Zero wydatków.

## 5. E3.0: kwalifikacja dostępu i artefaktów modelu (2026-12-14)

Odczyt bez pobierania danych osób. [Oficjalne ABAW 10](https://affective-behavior-analysis-in-the-wild.github.io/10th/), sekcje AU Detection Challenge, Registration i General Information: 547 wideo, ok. 2,7 mln klatek z adnotacjami 12 AU. Rejestracja akademicka wymaga podpisanego EULA; opis dostępu dotyczy obrazów wykadrowanych/wyrównanych i adnotacji, nie gwarantuje surowych nagrań. [Formularz EULA akademickiego](https://drive.google.com/file/d/1StCT5NtE7acGSAYl2ki2gIBDcgwrx6uq/view?usp=sharing) został zidentyfikowany, lecz treść nie była dostępna w odczycie (UNAVAILABLE). Termin konkursu minął 15.03.2026; dostęp po konkursie niepotwierdzony. Nie złożono wniosku ani nie zaakceptowano umowy. Oficjalny test wymagał przesłania predykcji do serwera: niedopuszczalne w kontrakcie bez egress. Preferować jeden lokalny, etykietowany, rozłączny zbiór testowy wydzielony z dozwolonej części rozwojowej; oficjalna walidacja może być końcowym testem tylko jeżeli nigdy nie użyto jej do strojenia, prawa i rozłączność tożsamości są potwierdzone. Nie przypisywać tej procedurze statusu oficjalnego benchmarku ABAW. Jeżeli dostępne są tylko wyrównane twarze, wyniki skuteczności dotyczą tej domeny; end-to-end wydajność kamery wymaga oddzielnej kwalifikacji. [DISFA](https://mohammadmahoor.com/pages/databases/disfa/) wymaga odrębnej umowy. Brak uprawnionego korpusu; empiryczny benchmark odroczony.

| Składnik | Podstawa kwalifikacji | Decyzja |
| --- | --- | --- |
| Ekstraktor geometrii MediaPipe FaceMesh V2 | [Karta producenta z 15.09.2022, s. 1–2](https://storage.googleapis.com/mediapipe-assets/Model%20Card%20MediaPipe%20Face%20Mesh%20V2.pdf), Apache 2.0, 478 punktów 3D; [opis pakietu Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) wymienia detektor, FaceMesh i dodatkowy head blendshape. | Kandydat warunkowy. Licencja komponentu FaceMesh potwierdzona, nie stanowi dowodu praw do konkretnej wersji całego pakietu. Przed użyciem potwierdzić licencje pozostałych komponentów, przypiąć wersję i SHA-256 pliku, udokumentować znaną proweniencję i możliwy overlap danych pretrainingu. Bez eksportu blendshapes i transformacji; nie używać ich jako etykiet AU. |
| Kompaktowy model RGB | [Torchvision MobileNetV3-Small](https://docs.pytorch.org/vision/main/models/generated/torchvision.models.mobilenet_v3_small.html), [licencja kodu BSD-3-Clause](https://raw.githubusercontent.com/pytorch/vision/main/LICENSE); API umożliwia weights=None. | Proponowana architektura z losową inicjalizacją i głowicą wieloetykietową AU, bez wag ImageNet/VGGFace. Wersję biblioteki i budżet treningu ustalić w M1. Wagi wyuczone lokalnie mogą pozostać wyłącznie w dozwolonym magazynie i tylko jeśli umowa na to pozwala; bez automatycznej publikacji. |

Porównanie dotyczy całych konfiguracji systemowych, nie izolowanego efektu reprezentacji: ekstraktor landmarków jest wytrenowany zewnętrznie, model RGB od zera. Tę asymetrię trzeba ujawnić, nie interpretować różnicy jako czystego efektu geometrii ani jako przewagi nad SOTA. Dla obu metod stosować te same klatki i etykiety, rozdzielić koszty detekcji i klasyfikacji, raportować ważne wyjścia i czas całej ścieżki; nie usuwać błędów detekcji z mianownika. Nie używać cech identyfikacyjnych, danych klinicznych ani zewnętrznego serwera.

Rozstrzygnięcie E3: potwierdzono warunki rejestracji, ograniczenie oficjalnej ewaluacji i licencję wskazanego komponentu; nie potwierdzono praw do konkretnego korpusu ani pakietu, splitu i etykiet lokalnego testu. M0 PARTIAL; G0–G4 NOT_VERIFIED. Nie zamrażano protokołu, nie uruchamiano treningu, nie pobierano modeli ani wideo, nie wykonywano testów. Następny zakres bez nowej zgody: techniczna walidacja dokumentacji i spójności ograniczeń; eksperyment odroczony do uzyskania uprawnień.
