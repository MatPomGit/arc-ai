# Roadmap: MSC-AAL-P09: Prywatność i użyteczność

Wersja 0.1.4, 2026-12-14. Plan PROPOSED. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

Metodologia: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex); nie powtarzać ani zmieniać ich parametrów w tym planie. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów. Issues dotyczą tylko konkretnych usterek, blokad i wspólnych zależności; ich stan nie zastępuje statusu etapów w roadmapie.
Wspólne zależności: [Platforma #20](https://github.com/MatPomGit/arc-ai/issues/20), [bramki #21](https://github.com/MatPomGit/arc-ai/issues/21); [dane #19](https://github.com/MatPomGit/arc-ai/issues/19) tylko w zakresie stosowalnych wspólnych mechanizmów, nie jako dowód dostępu do danych tej pracy. Zasady: [dane](../../docs/data-policy.md), [odtwarzalność](../../REPRODUCIBILITY.md), [publikacja](../../docs/publication-policy.md), [standard ARC](../../docs/arc-standard.md).

| ID | Zadanie i kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- |
| T01 | Rozstrzygnąć odrębność od P01/P03 i wiarygodność modelu zagrożeń. | brak | PARTIAL |
| T02 | Uzgodnić regułę oceny frontu kompromisu; protokół. | T01 GO | BLOCKED |
| T03 | Przygotować adaptery agregacji i niezależny model rekonstrukcji; testy. | T02 | BLOCKED |
| T04 | Sprawdzić siłę komparatora i rozłączność gospodarstw; raport. | T03 | BLOCKED |
| T05 | Ocenić zamrożone poziomy agregacji na legalnych śladach; manifest. | T04 GO i wymagane zgody | BLOCKED |
| T06 | Ocenić niepewność frontu i wrażliwość na model rekonstrukcji; raport. | T05 | BLOCKED |
| T07 | Zredagować zweryfikowane wyniki i przeprowadzić odbiór manuskryptu; kompilacja i decyzja właściciela. | T06 | BLOCKED |

Następne zadanie: T01 po uzyskaniu nowego dowodu kwalifikacji danych lub decyzji właściciela o ścieżce syntetycznej; T02 dopiero po GO. Odbiór wymaga odnośnika do dowodu i exact SHA; statusy początkowe nie cofają wcześniejszego postępu. Bez aktywacji IDEA/HOLD bez zgody właściciela.

## Audyt metodologiczny T01 (2026-12-13, PARTIAL)

Baza 03f1862a31e4dba9857a7e381e555a918085cb85. Wybrano front Pareto bez arbitralnej punktacji. Główna ocena: przewaga ataku rekonstrukcji nad priorem przy spełnionych ograniczeniach recall i fałszywych alarmów. Poziomy agregacji i model zagrożeń zamrozić przed testem; brak etykiet zdarzeń uniemożliwia rzeczywisty pomiar użyteczności. Punkt odniesienia: Related AAL-P01 (disclosure contract) and AAL-P03 (event-label feasibility); full privacy literature review pending. Wdrożono warunkowe rozstrzygnięcie w study.md, study.yaml i main.tex. Bez GO, aktywacji i dowodu danych. Następne T01: odbiór odrębności, pełna kwalifikacja danych oraz literatura; T02 dopiero po GO.

E4.0 (PR #89, E3-89-03): doprecyzowano estymand i wybór wyłącznie na walidacji w study.yaml, study.md i main.tex. T01 pozostaje PARTIAL; kwalifikacja danych, literatura, progi i precyzja przed zamrożeniem.

## T01: odrębność, model zagrożeń i kwalifikacja danych (2026-12-14)

Baza [92ac0687fb837130c5a729d1232c115d4d6f265f](https://github.com/MatPomGit/arc-ai/commit/92ac0687fb837130c5a729d1232c115d4d6f265f). Porównano protokoły P01/P03/P09 oraz Issues #19–#21. P01 mierzy niezawodność architektury i zgodność z kontraktem ujawniania, P03 skuteczność detektora anomalii, P09 zmianę przewagi rekonstrukcji rutyn przy ograniczeniach użyteczności detektora. Odrębność estymandu potwierdzona na poziomie projektu, nie wyników. Nie powielać benchmarku niezawodności ani strojenia detektora P03.

### Literatura ukierunkowana (metadane i abstrakty, nie przegląd systematyczny)

- [Apthorpe i in. (2019), Keeping the Smart Home Private with Smart(er) IoT Traffic Shaping, PoPETs](https://petsymposium.org/popets/2019/popets-2019-0040.php): wnioskowanie o aktywności mimo szyfrowania uzasadnia ocenę ujawnianych metadanych. Dotyczy ruchu sieciowego i kształtowania ruchu, nie ograniczonego frontu detekcji anomalii na agregatach zdarzeń.
- [Privacy and utility preserving sensor-data transformations (2020)](https://www.sciencedirect.com/science/article/pii/S1574119220300201): bezpośrednio pokrewny kompromis transformacji danych, rozdzielenie pożądanych i wrażliwych wniosków; nie deklarować nowości samej idei. Dostępny abstrakt, pełny tekst niezweryfikowany.
- [Active Privacy-Utility Trade-off Against Inference in Time-Series Data Sharing (2022, preprint)](https://arxiv.org/abs/2202.05833): model odbiorcy honest-but-curious i sekwencyjna polityka ujawniania; P09 ogranicza się do porównania statycznych agregacji i konkretnej użyteczności AAL, bez optymalizacji RL i bez gwarancji formalnej prywatności.

Wkład porównawczy jest zasadny warunkowo: sparowany kontrast na rozłącznych gospodarstwach, przy zamrożonym ograniczeniu recall i fałszywych alarmów. Model pasywnego odbiorcy jest wiarygodny jako ograniczony model zagrożeń, nie jako model wszystkich przeciwników. Prior i modele porównawcze muszą mieć jednakowe założenia dostępu do informacji pomocniczych; surowy ślad służy wyłącznie jako kontrolowane odniesienie badawcze, a nie publicznie udostępniony materiał. Etykiety rutyn i anomalii są prawdą referencyjną ewaluatora, nie wejściem dostępnym odbiorcy na teście. Agregacja nie jest anonimizacją, a obniżona przewaga wybranych modeli nie ogranicza matematycznie ryzyka innych metod.

### Kwalifikacja danych

Wykorzystano istniejący audyt [P03 T01](../MSC-AAL-P03/ROADMAP.md) z 2026-12-14 bez ponownego pobierania danych. CASAS Free Living (189 domów, [DOI](https://doi.org/10.5281/zenodo.15708568)) jest kandydatem do oceny rutyn, ale nie potwierdzono niezależnych etykiet anomalii na poziomie zdarzeń ani kompletu etykiet rutyn w tych samych kwalifikowanych domach. MIRATAR ([DOI](https://doi.org/10.5281/zenodo.15800926)) nie zapewnia potwierdzonej rozdzielczości zdarzeniowej; CASAS Cognitive Errors ([DOI](https://doi.org/10.5281/zenodo.15716889)) i SPHERE ([DOI](https://doi.org/10.1038/s41597-023-02017-1)) nie zapewniają niezależności gospodarstw. Nie wolno łączyć metryk prywatności i użyteczności z różnych populacji jako sparowanego frontu. Licencja zbioru nie zastępuje kwalifikacji celu przetwarzania i ochrony prywatności.

Rozstrzygnięcie: rekomendacja NO-GO dla obecnej ścieżki empirycznej przy dostępnych dowodach; odrębność oraz ograniczony model zagrożeń uzasadnione, brak kwalifikowanego wspólnego materiału. T01 pozostaje PARTIAL do decyzji właściciela i potwierdzenia źródła lub odrębnie zatwierdzonej ścieżki wyłącznie syntetycznej. Ta ostatnia pozwoli ocenić własności generatora, nie prywatność rzeczywistych gospodarstw. Nie aktywowano badania, nie pobierano śladów, nie uruchamiano benchmarku; T02–T07 pozostają zależne od T01 GO. Nie powtarzać kwalifikacji bez nowego dowodu.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; legalne ślady z rozłącznych gospodarstw lub odrębnie zatwierdzona ścieżka syntetyczna, front prywatność–użyteczność. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu i spełnieniu wcześniejszych kryteriów.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |
