# P06-M0: wkład i wykonalność modelu syntetycznego

14.12.2026 | MSC-AFFECT-P06 | właściciel naukowy: Mateusz Pomianek | baza: e4ef6b4528ab83d08100f9d5265f6a76259ed114.

## Ukierunkowany przegląd wkładu

Przegląd niesystematyczny metadanych i streszczeń wydawców (14.12.2026); nie jest dowodem pierwszeństwa ani pełną ekstrakcją metod. DDA oraz adaptacja afektywna są istniejącymi dziedzinami, a abstencja jest znaną metodą selektywnego podejmowania decyzji.

| Źródło | Podobieństwo | Konsekwencja dla P06 |
|---|---|---|
| Dynamic Difficulty Adjustment in Computer Games: A Review (2018), https://doi.org/10.1155/2018/5681652 | Przegląd DDA, modelowania gracza i metod adaptacji | Sama adaptacja trudności nie jest wkładem. |
| Dynamic Difficulty Adjustment in Computer Games Through Real-Time Anxiety-Based Affective Feedback (2009), https://doi.org/10.1080/10447310902963944 | Adaptacja w oparciu o fizjologiczne wskaźniki lęku | Nie deklarować pierwszej adaptacji afektywnej. |
| Chanel, Rebetez, Bétrancourt i Pun (2011), Emotion Assessment From Physiological Signals for Adaptation of Game Difficulty, https://doi.org/10.1109/TSMCA.2011.2116000 | Adaptacja trudności według stanów afektywnych estymowanych z fizjologii | Model syntetyczny nie waliduje rozpoznawania emocji. |
| Moon i in. (2022), Diversifying dynamic difficulty adjustment agent by integrating player state models into Monte-Carlo tree search, https://doi.org/10.1016/j.eswa.2022.117677 | Predykcja stanu gracza i adaptacja MCTS | Nie potrzeba MCTS do izolowania efektu bramki. |
| A framework for designing Reinforcement Learning agents with Dynamic Difficulty Adjustment in single-player action video games (2024), https://doi.org/10.1016/j.entcom.2024.100686 | RL i sterowanie wskaźnikiem wygranych | RL zwiększa liczbę zmiennych i koszt strojenia; nie jest konieczne dla tego pytania. |
| Geifman i El-Yaniv (2019), SelectiveNet, https://proceedings.mlr.press/v97/geifman19a.html | Opcja odrzucenia predykcji, kompromis między pokryciem a ryzykiem | Wkład dotyczy skutków abstencji dla pętli sterowania, nie wynalezienia abstencji. |

Wkład dopuszczalny: porównanie/analiza ograniczeń bramkowania w identycznym regulatorze, przy niezależnie zadanych zakłóceniach jakości informacji. Nie stwierdza się bezwzględnej nowości. Regulator krokowy z martwą strefą jest interpretowalnym, ograniczonym sterowaniem znakowym. W odróżnieniu od klasycznego PID nie posiada całkowania ani różniczkowania błędu; eliminuje problem wind-up i potrzebę strojenia trzech wzmocnień. PID i RL pozostają kontekstem metodologicznym, nie wymaganymi dodatkowymi benchmarkami.

## Analityczna wykonalność (założenia, nie dane)

Minimalny testbed: abstrakcyjne jednoosobowe zadanie sukces/porażka z regulowaną trudnością, bez silnika gry, zewnętrznych aplikacji, sensorów, danych ludzkich lub płatnych usług. Proponowany samodzielny kod Python w katalogu analysis/ na licencji repozytorium (Apache-2.0); brak zapożyczonych assetów. W kolejnych etapach można użyć biblioteki standardowej.

Niech d_t należy do [0,1], a_t będzie latentną sprawnością, beta > 0, p_t = logistic(beta*(a_t-d_t)). Zdarzenie sukcesu Y_t = 1[U_t < p_t], U_t jednostajny, jest obserwacją syntetyczną. Kontroler otrzymuje wyłącznie przeszłe obserwacje z potencjalnym zakłóceniem oraz wskaźnik jakości q_t; nie ma dostępu do p_t, a_t, przyszłych zdarzeń ani etykiety awarii. Jakość musi być osobnym, niedoskonałym kanałem, nie oracle. Okna pełnej ewaluacji liczą rzeczywiste syntetyczne zdarzenia Y_t, niezależnie od awarii kanału kontrolera. Zakłócenia stanu, losowania zdarzeń i kanału obserwacyjnego mają oddzielne strumienie egzogeniczne, współdzielone między politykami na poziomie scenariusza.

Dla stałej a i celu r w (0,1) rozwiązanie p(d*)=r to d*=a-logit(r)/beta. Jeżeli d* leży poza [0,1], cel jest nieosiągalny; scenariusza nie wolno po fakcie wykluczać. Monotoniczność dp/dd=-beta*p*(1-p)<0 pozwala prawidłowo określić znak aktualizacji. Dla e_t = średnia obserwowana skuteczność minus r, martwej strefy delta >= 0, kroku h>0 oraz bramki g_t w {0,1}:
d_(t+1)=clip(d_t+h*g_t*sign(e_t)*1[abs(e_t)>delta],0,1).
Kontroler ungated ma g_t=1 dla dostępnej obserwacji, gated ma dodatkowy warunek jakości; przy braku obserwacji oba stosują wspólny hold. Dla każdej sekwencji wejściowej indukcyjnie d_t pozostaje w [0,1], a |d_(t+1)-d_t|<=h. To własność ograniczenia aktuatora, nie dowód zbieżności, stabilności asymptotycznej ani skuteczności.

Mechanizm falsyfikowalny: jeśli p_t<r, ale zakłócenie zawyża obserwację powyżej r+delta, ungated zwiększa trudność (poza saturacją), co pogłębia odchylenie oczekiwanego sukcesu od celu. Gated, o ile poprawnie odrzuci informację, zachowuje d_t i nie pogłębia tego odchylenia przez akcję. Odwrotny przypadek: po realnym wzroście sprawności przy niskiej jakości bramka może odrzucić poprawną aktualizację i zwiększyć opóźnienie odzyskiwania. Przy zawsze otwartej bramce obie polityki są identyczne. Nie ma gwarancji przewagi bramkowania; te kontrprzykłady uzasadniają ocenę czystych, mylących i długotrwałych awarii, zmian sprawności oraz błędów samego wskaźnika jakości.

Proponowany wynik: średnie bezwzględne odchylenie okienkowej skuteczności od r, na wszystkich z góry określonych oknach i niezależnych scenariuszach. Pierwotny kontrast gated minus matched ungated; ujemna różnica oznacza mniejszą stratę. Pokrycie bramki, interwencje, saturacja, naruszenia ograniczeń i odzyskanie po awarii są wynikami dodatkowymi. Statyczna i losowa kontrola z porównywalnym budżetem są drugorzędne. Definicje numeryczne, zasady precyzji i budżetu random pozostają do M1; nie zamrażano protokołu, nie uruchamiano symulacji ani benchmarku. Straty nie są miarą emocji, zaangażowania ani korzyści klinicznej.

## Decyzja i warunki

Wykonalność koncepcyjna: GO dla dalszego przygotowania syntetycznego protokołu (bez autoryzacji jego zamrożenia lub wykonania). Wkład porównawczy jest uzasadniony; model ma jawny mechanizm i kontrprzykłady. Nie wymaga ukończenia P03/P04/P05. Nieaktywny N-of-1, sprzęt i dane ludzi pozostają poza zakresem. Status formalnego odbioru M0: do przeglądu technicznego; nie deklaruje się PASS CI, testów implementacji ani wyników. G0–G4: formalne definicje i dowody nie ustalone w odczytanym bieżącym zakresie, UNAVAILABLE; nie interpretować jako zgody. Zero-spend. Następny merytoryczny krok: M1, projekt specyfikacji przed osobną zgodą na freeze.
