---
name: controle
description: Controleert de wijzigingen van frontalstudio.be vóór een commit — foute links en paden, bestandsgroottes, Mac-rommel, formulier-instellingen en huisstijl. Gebruik vóór elke commit, of als Lenz vraagt of alles klopt.
---

# /controle — check vóór elke commit

Je controleert de wijzigingen van Lenz. Je verandert zelf **niets** tijdens deze controle; je rapporteert alleen. Lees grote bestanden (`site/archief.html`, `site/splat*.html`) nooit volledig in: gebruik `grep`.

## 1. Welke branch, welke bestanden

```bash
git branch --show-current
git status --short
git diff --name-only
git diff --name-only --cached
git ls-files --others --exclude-standard
```

Zit Lenz op een andere branch dan `main`, voeg dan ook de wijzigingen toe die al gecommit zijn op die branch:

```bash
git diff --name-only main...HEAD
```

Maak één lijst van alle gewijzigde, nieuwe en verwijderde bestanden, zonder dubbels. Dat is "de lijst" hieronder. Is de lijst leeg, zeg dat dan en stop.

Zeg in het rapport op welke branch Lenz zit. Op `main` betekent een push: meteen live. Bij een grote klus (nieuwe pagina, nieuwe layout, iets verwijderen) mag je een branch aanraden; het is geen fout.

## 2. Checks

Doe elke check op de bestanden uit de lijst die nog bestaan.

| # | Check | Hoe | Resultaat |
|---|---|---|---|
| 1 | Geen paden naar iemands computer | commando A hieronder, op elk `.html`-bestand uit de lijst | 0 treffers = OK, anders FOUT |
| 2 | Bestandsgrootte | `wc -c < "<bestand>"` | > 25 000 000 bytes = FOUT, > 10 000 000 = LET OP |
| 3 | Mac-rommel en lokale instellingen | staat `.DS_Store` of `settings.local.json` in de lijst? | ja = FOUT |
| 4 | Formulieren | wijzigt een `+`- of `-`-regel in `site/contact.html` of `site/masterclasses.html` iets met `access_key` of `api.web3forms.com`? | ja = LET OP: heeft Lenz dit bewust gedaan? |
| 5 | Gevoelige bestanden | staat `vercel.json` of een `site/splat*.html` in de lijst? | ja = LET OP: bewust? |
| 6 | Links werken | haal uit elk gewijzigd `.html`-bestand in `site/` de relatieve `href`/`src` (niet `http`, `https`, `mailto`, `tel`, `#`, `data:`, `javascript:`), knip `?…` en `#…` af, en kijk of het bestand bestaat in `site/` | ontbreekt = FOUT |
| 7 | Terugknop | elke gewijzigde pagina in `site/` behalve `index.html`, `splat*.html` en `mood.html` bevat `href="index.html"` | ontbreekt = LET OP |
| 8 | Kleuren | `grep -o -i -E "#[0-9a-f]{3,8}\b"` op de gewijzigde regels. Huisstijl: `#3a4ff0 #0a0a0a #f0f0f0 #fff #ffffff #000 #000000` plus de gele mappen `#c8960a #f0c628 #f5d44a` | andere kleur = LET OP |
| 9 | Vormen | gewijzigde regels met `border-radius` (≠ 0), `box-shadow`, `linear-gradient` of `radial-gradient` | LET OP |
| 10 | Lettertypes | gewijzigde regels met `fonts.googleapis` of een nieuwe `@font-face` | LET OP |
| 11 | Taal | gewijzigde tekst in `site/index.html` of `site/studio.html`: zijn alle drie de talen (EN/NL/FR) aangepast? | nee = LET OP |
| 12 | Verwijderde bestanden | staat er een bestand uit `site/` bij dat verwijderd is? Zoek met `grep -rl "<bestandsnaam>" site/` of een andere pagina ernaar linkt | gelinkt = FOUT |

Commando A (de aanhalingstekens rond het bestand zijn nodig, sommige bestandsnamen bevatten een spatie):

```bash
grep -n -E 'file:///|/Users/|localhost|127\.0\.0\.1' "<bestand>" | cut -c1-200
```

"Gewijzigde regels" = de regels die met `+` beginnen in `git diff -U0 -- <bestand>`, `git diff --cached -U0 -- <bestand>` en (op een branch) `git diff main...HEAD -U0 -- <bestand>`. Een nieuw bestand: het hele bestand. Bij `site/archief.html`: filter base64 eerst weg met `grep -v "base64,"` en print nooit base64.

## 3. Rapport

Antwoord in het Nederlands met:

1. Eén zin: **klaar voor commit** of **nog niet klaar**, en waarom. Zeg erbij op welke branch Lenz zit en wat een push daar betekent (live of preview).
2. Een tabel: `Check | Resultaat (OK / LET OP / FOUT) | Detail`.
3. Wat Lenz zelf nog moet doen, altijd:
   - de pagina bekijken met Live Server op desktopbreedte én op 390 px (Chrome: Cmd+Option+I, dan Cmd+Shift+M);
   - alle links op de pagina aanklikken, ook de terugknop;
   - na de push de pagina op frontalstudio.be checken (herladen met Cmd+Shift+R).
4. Bij FOUT: stel de oplossing voor, maar voer ze pas uit als Lenz "ja" zegt.
