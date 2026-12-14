# P06-M0: wkład i wykonalność modelu syntetycznego

14.12.2026 | MSC-AFFECT-P06 | właściciel naukowy: Mateusz Pomianek | baza: e4ef6b4528ab83d08100f9d5265f6a76259ed114.

## Ukierunkowany przegląd wkładu

Przegląd niesystematyczny metadanych i streszczeń wydawców (14.12.2026); nie jest dowodem pierwszeństwa ani pełną ekstrakcją metod. DDA oraz adaptacja afektywna są istniejącymi dziedzinami, a abstencja jest znaną metodą selektywnego podejmowania decyzji.

| Źródło | Podobieństwo | Konsekwencja dla P06 |
|---|---|---|
| Zohaib (2018), Dynamic Difficulty Adjustment (DDA) in Computer Games: A Review, https://doi.org/10.1155/2018/5681652 | Przegląd DDA, modelowania gracza i metod adaptacji | Sama adaptacja trudności nie jest wkładem. |
| Liu, Agrawal, Sarkar i Chen (2009), Dynamic Difficulty Adjustment in Computer Games Through Real-Time Anxiety-Based Affective Feedback, https://doi.org/10.1080/10447310902963944 | Adaptacja w oparciu o fizjologiczne wskaźniki lęku | Nie deklarować pierwszej adaptacji afektywnej. |
| Chanel, Rebetez, Bétrancourt i Pun (2011), Emotion Assessment From Physiological Signals for Adaptation of Game Difficulty, https://doi.org/10.1109/TSMCA.2011.2116000 | Adaptacja trudności według stanów afektywnych estymowanych z fizjologii | Model syntetyczny nie waliduje rozpoznawania emocji. |
| Moon i in. (2022), Diversifying dynamic difficulty adjustment agent by integrating player state models into Monte-Carlo tree search, https://doi.org/10.1016/j.eswa.2022.117677 | Predykcja stanu gracza i adaptacja MCTS | Nie potrzeba MCTS do izolowania efektu bramki. |
| A framework for designing Reinforcement Learning agents with Dynamic Difficulty Adjustment in single-player action video games (2024), https://doi.org/10.1016/j.entcom.2024.100686 | RL i sterowanie wskaźnikiem wygranych | RL zwiększa liczbę zmiennych i koszt strojenia; nie jest konieczne dla tego pytania. |
| Geifman i El-Yaniv (2019), SelectiveNet, https://proceedings.mlr.press/v97/geifman19a.html | Opcja odrzucenia predykcji, kompromis między pokryciem a ryzykiem | Wkład dotyczy skutków abstencji dla pętli sterowania, nie wynalezienia abstencji. |

Wkład dopuszczalny: porównanie/analiza ograniczeń bramkowania w identycznym regulatorze, przy niezależnie zadanych zakłóceniach jakości informacji. Nie stwierdza się bezwzględnej nowości. Regulator krokowy z martwą strefą jest interpretowalnym, ograniczonym sterowaniem znakowym. W odróżnieniu od klasycznego PID nie posiada całkowania ani różniczkowania błędu; eliminuje problem wind-up i potrzebę strojenia trzech wzmocnień. PID i RL pozostają kontekstem metodologicznym, nie wymaganymi dodatkowymi benchmarkami.

Dodatkowe źródła porównawcze (E3, 14.12.2026): Dynamic Difficulty Balancing for Cautious Players and Risk Takers (2012), https://doi.org/10.1155/2012/625476, wykorzystuje filtr cząsteczkowy do estymacji charakterystyk gracza; probabilistyczne modelowanie gracza nie jest samo w sobie wkładem P06. Dynamic Difficulty Adjustment in a VR Game: Comparing Fixed Progression with Two Adaptive Progression Strategies (2026), https://doi.org/10.3390/electronics15173929, stanowi kontekst porównań polityk i uzasadnia izolowanie pojedynczego komponentu. Nie wykazano, że żadne wcześniejsze rozwiązanie nie stosuje bramki. Uzasadniona jest analiza porównawcza warunków, w których bramka pomaga lub szkodzi, nie roszczenie pierwszeństwa. Sprawdzono zgodność tytułów i identyfikatorów wszystkich sześciu pierwotnych pozycji w indeksach wydawców, PMLR i metadanych instytucjonalnych; poziom dowodu: metadane/streszczenia, nie pełne teksty.

## Analityczna wykonalność (założenia, nie dane)

Minimalny testbed: abstrakcyjne jednoosobowe zadanie sukces/porażka z regulowaną trudnością, bez silnika gry, zewnętrznych aplikacji, sensorów, danych ludzkich lub płatnych usług. Proponowany samodzielny kod Python w katalogu analysis/ na licencji repozytorium (Apache-2.0); brak zapożyczonych assetów. W kolejnych etapach można użyć biblioteki standardowej.

Niech d_t należy do [0,1], a_t będzie latentną sprawnością, beta > 0, p_t = logistic(beta*(a_t-d_t)). Zdarzenie sukcesu Y_t = 1[U_t < p_t], U_t jednostajny, jest obserwacją syntetyczną. Kontroler otrzymuje wyłącznie przeszłe obserwacje z potencjalnym zakłóceniem oraz wskaźnik jakości q_t; nie ma dostępu do p_t, a_t, przyszłych zdarzeń ani etykiety awarii. Jakość musi być osobnym, niedoskonałym kanałem, nie oracle. Okna pełnej ewaluacji liczą rzeczywiste syntetyczne zdarzenia Y_t, niezależnie od awarii kanału kontrolera. Zakłócenia stanu, losowania zdarzeń i kanału obserwacyjnego mają oddzielne strumienie egzogeniczne, współdzielone między politykami na poziomie scenariusza.

Dla stałej a i celu r w (0,1) rozwiązanie p(d*)=r to d*=a-logit(r)/beta. Jeżeli d* leży poza [0,1], cel jest nieosiągalny; scenariusza nie wolno po fakcie wykluczać. Monotoniczność dp/dd=-beta*p*(1-p)<0 pozwala prawidłowo określić znak aktualizacji. Dla e_t = średnia obserwowana skuteczność minus r, martwej strefy delta >= 0, kroku h>0 oraz bramki g_t w {0,1}:
d_(t+1)=clip(d_t+h*g_t*sign(e_t)*1[abs(e_t)>delta],0,1).
Kontroler ungated ma g_t=1 dla dostępnej obserwacji, gated ma dodatkowy warunek jakości; przy braku obserwacji oba stosują wspólny hold. Dla każdej sekwencji wejściowej indukcyjnie d_t pozostaje w [0,1], a |d_(t+1)-d_t|<=h. To własność ograniczenia aktuatora, nie dowód zbieżności, stabilności asymptotycznej ani skuteczności. Dowód: projekcja clip na [0,1] jest 1-Lipschitz i clip(d_t)=d_t dla d_t w tym przedziale; zatem różnica po projekcji jest nie większa od modułu surowego przyrostu, który należy do {-h,0,h}. Warunek początkowy d_0 w [0,1] jest konieczny. Aktualizacja następuje po zamknięciu okna obserwacji, a obowiązuje dopiero w następnym oknie; w M1 należy jednoznacznie odróżnić indeks zdarzenia od indeksu okna.

Mechanizm falsyfikowalny: jeśli p_t<r, ale zakłócenie zawyża obserwację powyżej r+delta, ungated zwiększa trudność (poza saturacją), co pogłębia odchylenie oczekiwanego sukcesu od celu. Gated, o ile poprawnie odrzuci informację, zachowuje d_t i nie pogłębia tego odchylenia przez akcję. Odwrotny przypadek: po realnym wzroście sprawności przy niskiej jakości bramka może odrzucić poprawną aktualizację i zwiększyć opóźnienie odzyskiwania. Przy zawsze otwartej bramce obie polityki są identyczne. Nie ma gwarancji przewagi bramkowania; te kontrprzykłady uzasadniają ocenę czystych, mylących i długotrwałych awarii, zmian sprawności oraz błędów samego wskaźnika jakości.

Proponowany wynik: średnie bezwzględne odchylenie okienkowej skuteczności od r, na wszystkich z góry określonych oknach i niezależnych scenariuszach. Pierwotny kontrast gated minus matched ungated; ujemna różnica oznacza mniejszą stratę. Pokrycie bramki, interwencje, saturacja, naruszenia ograniczeń i odzyskanie po awarii są wynikami dodatkowymi. Statyczna i losowa kontrola z porównywalnym budżetem są drugorzędne. Definicje numeryczne, zasady precyzji i budżetu random pozostają do M1; nie zamrażano protokołu, nie uruchamiano symulacji ani benchmarku. Straty nie są miarą emocji, zaangażowania ani korzyści klinicznej.

## Recenzja techniczna E3 (14.12.2026)

Sprawdzono algebraicznie znak pochodnej, równowagę, ograniczenie projekcji i kontrprzykłady. Znak efektu jest poprawny przy stałej sprawności w rozpatrywanym kroku. W przypadku losowych zmian sprawności nie można przypisać całej zmiany odchylenia działaniu regulatora. W M1 należy precyzyjnie zdefiniować okna, czas dostępności obserwacji i q, brak wycieku stanu latentnego, fałszywe akceptacje/odrzucenia jakości oraz scenariusze bez awarii. Jakość q nie jest zwalidowaną niepewnością predykcyjną ani pomiarem afektu; tytuł docelowy i wnioski w M6 muszą odpowiadać rzeczywiście użytym sygnałom, w razie braku walidacji afektu preferować termin quality-gated difficulty control. Nie wykonywano badań, numerycznej symulacji ani testów implementacji. Własny przegląd techniczny, nie niezależna recenzja.

## Walidacja E4 (14.12.2026)

Na podstawie wzoru z wersji `1e9cf846c37f869f01670c9f3546bfa6895a2270` wykonano lokalny deterministyczny test tożsamości matematycznych w Pythonie 3.13.5. To test referencyjny równania M0, nie test produkcyjnego kodu M2–M4 ani eksperyment M5. Nie użyto losowań, danych, strojenia ani parametrów protokołu; wartości poniżej są wyłącznie przypadkami testowymi.

```python
from fractions import Fraction as F
from itertools import product
import math

def step(d, e, delta, h, g):
    sign = (e > 0) - (e < 0)
    return min(F(1), max(F(0), d + h*g*sign*(abs(e) > delta)))

def p(a, d, b):
    return 1/(1+math.exp(-b*(a-d)))

n = 0
for d, e, delta, h, g in product(
    [F(i,10) for i in range(11)],
    [F(i,10) for i in range(-10,11)],
    [F(0),F(1,10),F(1,5)],
    [F(1,100),F(1,10),F(1,2),F(1),F(2)], [0,1]
):
    new = step(d,e,delta,h,g)
    assert 0 <= new <= 1 and abs(new-d) <= h
    if not g or abs(e) <= delta:
        assert new == d
    elif e > 0:
        assert new >= d
    else:
        assert new <= d
    n += 1
m = 0
for a,b,r in product([-.2,.2,.5,.8,1.2],[.5,2,8],[.2,.5,.8]):
    d = a-math.log(r/(1-r))/b
    assert math.isclose(p(a,d,b),r,abs_tol=1e-12)
    m += 1
d,h,delta,r = F(1,2),F(1,10),F(1,20),.5
for a,benefit in [(0.4,True),(0.7,False)]:
    hold = abs(p(a,float(step(d,F(1,5),delta,h,0)),8)-r)
    act = abs(p(a,float(step(d,F(1,5),delta,h,1)),8)-r)
    assert (hold < act if benefit else hold > act)
print(n,m,2)
```

Wynik wykonania: PASS, 6930 kombinacji przejścia (arytmetyka wymierna, w tym saturacja, granice martwej strefy i hold), 45 tożsamości równowagi (tolerancja bezwzględna 1e-12) oraz 2 przeciwstawne świadki analityczne. Równowaga algebraiczna poza [0,1] nie jest osiągalną nastawą. Test nie dowodzi stabilności dynamicznej ani przewagi średniej. Zakres M0: model i wkład koncepcyjny spełniają kryterium merytoryczne, integracja i obowiązkowe CI pozostają oddzielnymi bramkami. Nie uruchomiono pełnych walidatorów repozytorium lokalnie; ich status NOT_RUN lokalnie, CI dla odczytanego HEAD in_progress (run 49352553950). Po zmianie dokumentu wymagany jest CI nowego HEAD.

## Decyzja i warunki

Wykonalność koncepcyjna: GO dla dalszego przygotowania syntetycznego protokołu (bez autoryzacji jego zamrożenia lub wykonania). Wkład porównawczy jest uzasadniony; model ma jawny mechanizm i kontrprzykłady. Nie wymaga ukończenia P03/P04/P05. Nieaktywny N-of-1, sprzęt i dane ludzi pozostają poza zakresem. Status M0: merytoryczny przegląd E3 PASS dla wykonalności koncepcyjnej i wkładu porównawczego; E4 PASS dla testu referencyjnego równania; integracja pozostaje do następnych bramek; nie deklaruje się PASS CI, testów implementacji ani wyników. G0–G4: formalne definicje i dowody nie ustalone w odczytanym bieżącym zakresie, UNAVAILABLE; nie interpretować jako zgody. Zero-spend. Następny merytoryczny krok: M1, projekt specyfikacji przed osobną zgodą na freeze.
