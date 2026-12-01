# Runbook programu ARC

**Stan:** skonfigurowany program ARC AI, faza planowania badań. Nie zakłada się potwierdzonego dostępu do prywatnej infrastruktury.

1. Sprawdź `program.json`, `PROJECT_STATE.yaml` i aktualny commit. Przed zapisem rejestrów zweryfikuj ich właścicieli, brak prywatnych metadanych w repo publicznym i statusy naukowe.
2. Wykonaj izolowane testy statyczne i jednostkowe. Nie inicjuj submodułów lub zewnętrznego `audit-live` bez potrzeby i uprawnienia.
3. W trybie `reproduce` odtwarzaj przypięte gitlinki i snapshoty, nie aktualizuj ich automatycznie do HEAD.
4. W trybie `audit-live` sprawdzaj tylko aktualny zdalny stan przy posiadanych uprawnieniach. Nie zapisuj tokenów w repo, logu ani adresach URL.
5. Przy publicznym katalogu wywołaj `python scripts/build_public_catalog.py`, `python scripts/validate_pages.py` i przejrzyj realnie wygenerowany HTML. Publikacja wymaga osobnego zatwierdzenia.
6. Dla awarii, migracji lub rollbacku zachowaj przed zmianą kopię rejestrów, SHA i mapę dawnych URI, sprawdź statusy powiązanych projektów i nie przerywaj cudzych obliczeń.

**NOT_RUN** oznacza brak testu; wynik statyczny nie jest dowodem dostępu do prywatnych repozytoriów, reprodukcji ani poprawnego renderu Pages. Źródła: [REPRODUCIBILITY.md](../REPRODUCIBILITY.md), [submoduły](submodules.md), [polityka Pages](pages.md).

## Bramka ochrony gałęzi `main`

Przed scaleniem każdego PR właściciel administracyjny GitHub musi utrzymać **Require a pull request before merging** oraz włączyć **Require status checks to pass** dla joba `offline-arc-validation` (workflow `ARC research contract`). Niezależny przegląd stosuje się według etapów Research Autopilot; nie ustanawia się fikcyjnej recenzji. Należy zweryfikować źródło GitHub App i identyfikator statusu przed zapisaniem wymaganej kontroli. Stały bypass administratora należy wyłączyć albo ograniczyć do jawnej, audytowanej sytuacji awaryjnej. Dodatkowo nie wolno wykonywać push bezpośrednio do `main`.

**Stan API 2026-12-01:** aktywny ruleset `27795305` wymaga PR, lecz `required_status_checks` ma pustą listę, a rola administratora ma stały bypass. Status: `CI_NOT_ENFORCED`. Niniejszy plik **nie zmienia konfiguracji GitHub**. Zamknięcie bramki wymaga zapisania reguły w GitHub, ponownego odczytu API i negatywnego testu blokady merge. Zielony CI nie wystarcza jako dowód egzekwowania reguły. Decyzja właściciela z 2026-12-01: obowiązkowy pozytywny CI dla każdego PR, niezależnie od klasy ryzyka; FAIL, SKIPPED i brak wyniku blokują merge. Do czasu potwierdzenia rulesetu nie scalać bez zweryfikowanego sukcesu CI na aktualnym HEAD.
