# MSC-AAL-P01: Privacy-Aware Fault-Tolerant Edge AI Architecture for Assisted Living

Stan: kandydatura badawcza (IDEA_HOLD), bez zatwierdzonego eksperymentu i bez potwierdzonych wyników. Właściciel naukowy: Mateusz Pomianek.

[Manuskrypt koncepcyjny](main.tex) opisuje proponowaną architekturę, model awarii, granice zaufania i metodologię benchmarku. [Plan badań](study.yaml) zawiera definicje wyniku głównego i hipotez. Badanie zakłada sparowane scenariusze syntetyczne, bez uczestników.

Wynik główny: odsetek kwalifikujących się zdarzeń bez poprawnego efektu logicznego do terminu usługi AAL, przy wspólnych ograniczeniach funkcjonalnych i prywatności. Wyniki wtórne obejmują utratę do końca rekoncyliacji i czas odzyskania. [Kod T03](analysis/aal_p01.py) zawiera orakl i deterministyczny adapter awarii na wirtualnej osi czasu; [testy jednostkowe](../../tests/test_aal_p01.py) wykorzystują wyłącznie ręcznie zdefiniowane przypadki syntetyczne. Nie są benchmarkiem architektur ani potwierdzeniem prywatności lub odporności sprzętowej.

Status pozostaje concept / deferred. Aktywacja wymaga uzasadnienia wkładu porównawczego lub replikacyjnego, wykonalności, zamrożenia protokołu i decyzji właściciela. Nie jest to prerejestracja ani decyzja o publikacji.
