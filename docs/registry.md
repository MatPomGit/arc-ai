# Kanoniczne rejestry programu ARC

`manuscripts/MSC-*/article.yaml` jest kanonicznym źródłem lokalnych artykułów; `config/papers-v2.json` jest sprawdzaną projekcją rejestru dla zgodności zewnętrznych konsumentów. Zawiera: identyfikator MSC, tytuł, linię badawczą, `research_state`, `publication_stage`, `relation`, `owner`, `manuscript`, `study_plan`, zgodę na umieszczenie w katalogu, DOI, odnośniki i `stage_evidence`. Status naukowy i etap publikacji są oddzielne. Projekcja paper.v3 z article.yaml obejmuje metadane i zależności; wszystkie wspólne pola muszą być zgodne z rejestrem. Rekord zewnętrzny nie wymaga lokalnej kopii article.yaml.

- `owner.mode=local`: kanoniczne źródło LaTeX znajduje się w tym ARC, `owner.project_id=null`; `owner.repository` musi dokładnie odpowiadać `program.json:repository_full_name`. Katalog wskazany w `manuscript_root` to `manuscripts/` (nowe ARC) lub `papers/` (zgodność z ARC Neuro). Nie rejestruj fikcyjnego `msc-*`.
- `owner.mode=external`: `project_id` wskazuje projekt z `config/projects.json`, a `owner.repository` musi odpowiadać jego repozytorium. Lokalny plan nie jest kopią kanonicznego manuskryptu.
- `relation=related`: niezależny program wskazuje pozycję innego właściciela. Jeżeli lokalizacja właściciela kanonicznego jest poufna, dopuszcza się wyłącznie rekord `owner: {mode: external, repository: null, project_id: null, redacted: true}` z `relation=related`, `public_listing=false` i bez wskazania kanonicznego TeX lub planu. Nie poświadcza to tożsamości właściciela; pełna weryfikacja pozostaje po stronie uprawnionego indeksu Research Autopilot. Globalną unikalność ID kontroluje Research Autopilot.
- `config/dependencies-v2.json`: każda zależność w `tools`, `equipment` lub `datasets` wskazuje **dokładnie jedno** z `paper_id` albo `project_id`. Bez duplikowania kodu i kart aparatury.
- `config/research-lines.json`: lista zdefiniowanych linii programu. Same metody (np. eye tracking) nie stanowią osobnych ARC.

`PROJECT_STATE.yaml` przechowuje stan operacyjny i kontrolne liczniki zgodne z rejestrami. Stare v1 obsługuje walidator kompatybilności; przejście wymaga migratora (faza C). Nie twórz osobnego ręcznie utrzymywanego `manuscript_register.md` ani `publication_register.md`.

Publiczna strona jest niezależną, dopuszczaną projekcją `site/`. `public_listing=true` nie zastępuje zgody na wdrożenie. Publiczne ARC nie może zawierać prywatnych metadanych nawet poza Pages.

Schematy: [program](../schemas/program.v2.schema.json), [projekty](../schemas/projects.v2.schema.json), [artykuły](../schemas/papers.v2.schema.json), [zależności](../schemas/dependencies.v2.schema.json).
