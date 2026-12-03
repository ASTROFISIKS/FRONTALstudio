---
name: commit-tekst
description: Stelt een korte Nederlandse commit-samenvatting voor de wijzigingen van frontalstudio.be voor, en op een branch ook een pull-request-tekst. Gebruik als Lenz klaar is met een aanpassing en wil committen.
---

# /commit-tekst — samenvatting voor GitHub Desktop

1. Bekijk wat er veranderd is, zonder grote bestanden in te lezen of base64 te printen:

   ```bash
   git branch --show-current
   git status --short
   git diff --stat
   git diff --cached --stat
   ```

   Op een andere branch dan `main` ook `git diff --stat main...HEAD`. Bekijk de inhoud van kleine bestanden met `git diff -- <bestand>`; bij `site/archief.html` alleen `git diff -U0 -- site/archief.html | grep -v "base64,"`.

2. Heeft Lenz `/controle` nog niet gedraaid in dit gesprek, raad het dan eerst aan.

3. Geef in het Nederlands:

   **Summary** (voor het veld *Summary* in GitHub Desktop, maximum 60 tekens, patroon `Pagina: wat er veranderde`):
   - voorbeelden: `Contact: terugknop naar home gerepareerd` · `Archief: ZLDR – Broederlijk Helen toegevoegd` · `Nieuwe pagina: workshops`

   **Description** (optioneel, voor het veld *Description*): twee of drie korte regels met wat en waarom.

4. Zit Lenz op een branch (niet `main`), geef dan ook een **pull-request-tekst** om op GitHub te plakken:

   ```
   ## Wat
   <één of twee zinnen>

   ## Waarom
   <één zin>

   ## Getest
   - [ ] Live Server, desktop
   - [ ] Live Server, 390 px (gsm)
   - [ ] Vercel-preview bekeken
   - [ ] /controle zonder FOUT
   ```

5. Sluit af met de klikvolgorde:
   - op `main`: *Commit to main* → *Push origin* → na ongeveer een minuut checken op frontalstudio.be;
   - op een branch: *Commit to <branch>* → *Publish branch* (of *Push origin*) → preview bekijken → *Create Pull Request* → *Merge pull request*.
