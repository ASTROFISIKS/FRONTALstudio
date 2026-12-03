# FRONTALstudio.be

Website van FRONTAL Studio VZW — onafhankelijke muziekstudio, Anspachlaan 77, 1000 Brussel.
Live op **https://frontalstudio.be**.

Gebouwd door Paulo Rietjens. Beheerd door **Lenz** sinds december 2026: onderhoud, nieuwe pagina's, verdere uitwerking.
Regels voor Claude Code en de huisstijl staan in [`CLAUDE.md`](CLAUDE.md).

## Hoe het werkt

```
aanpassen (Claude Code) → lokaal testen (Live Server) → /controle → commit + push naar main → Vercel zet live (± 1 min)
```

- Pure HTML/CSS/JS, geen build-stap. Wat in `site/` staat, staat online.
- `vercel.json`: `outputDirectory: "site"`, `cleanUrls: true`.
- Push naar `main` = live. Push naar een andere branch = preview-link, niet live.
- De repo blijft **publiek**: op het gratis Vercel-plan gaan commits van anderen dan de eigenaar alleen live bij een publieke repo.
- Domein frontalstudio.be bij Combell (domein + mailbox info@). A-records wijzen naar Vercel.
- Formulieren (contact, masterclasses) via Web3Forms → frontalstudiobxl@gmail.com.

## Structuur

```
FRONTALstudio/
├── CLAUDE.md                instructies + huisstijl (Claude Code leest dit automatisch)
├── README.md                dit bestand
├── .gitignore               houdt Mac-rommel en lokale instellingen buiten git
├── .claude/
│   ├── launch.json          lokale preview in de Claude-app (npx serve site, poort 3000)
│   └── skills/              commando's voor Claude: /controle /nieuwe-pagina /archief-release /commit-tekst
├── sjablonen/
│   └── pagina-sjabloon.html startpunt voor nieuwe pagina's (staat niet live)
├── vercel.json              hostingconfig
├── package.json             alleen metadata, geen dependencies
├── index.html, archief.html, studio.html   OUD (maart 2026) — staan niet live
└── site/                    ← DIT STAAT LIVE
    ├── index.html               homepage (bureaublad met mappen + 3D-scan)
    ├── studio.html              studio 1 + 2, gear, 3D-scans
    ├── archief.html             artiesten + releases + covers (8,3 MB, base64)
    ├── contact.html             contactformulier
    ├── masterclasses.html       masterclasses + inschrijfformulier
    ├── mood.html                FRONTAL Mood Radio (online op /mood, niet gelinkt)
    ├── splat.html               3D-scan Studio 1 (58,7 MB)
    ├── splat-studio2.html       3D-scan Studio 2 (60,4 MB)
    └── splat1.html, splat3.html, "splat 17.29.08.html", indexOUDEMOODAPP.html   oud, niet gelinkt
```

## Lokaal bekijken

- **VS Code + extensie Live Server:** open de map `FRONTALstudio`, rechtsklik `site/index.html` → *Open with Live Server*.
- **Claude desktop-app, tab Code:** vraag "start de preview". Gebruikt `.claude/launch.json` (vereist Node.js).

Niet dubbelklikken op de HTML-bestanden: via `file://` werken de 3D-scans en sommige scripts anders dan online.

## Een aanpassing live zetten

**Kleine aanpassing** (tekst, data, een link, een release):

1. GitHub Desktop → *Fetch origin* → *Pull origin* (op `main`).
2. Aanpassen met Claude Code, testen met Live Server (desktop + 390 px), `/controle` draaien.
3. Samenvatting invullen (`/commit-tekst` stelt er een voor) → *Commit to main* → *Push origin*.
4. Na ongeveer een minuut staat het op frontalstudio.be. Check het.

**Grote klus** (nieuwe pagina, nieuwe layout, iets weghalen):

1. *Current Branch* → *New Branch* → `lenz/wat-je-doet`.
2. Werken, testen, committen → *Publish branch*.
3. Op GitHub verschijnt bij je commit een Vercel-preview: bekijk de site daar, ook op je gsm.
4. *Create Pull Request* → *Merge pull request*. Dan staat het live.

**Terugdraaien:** GitHub Desktop → *History* → rechtsklik op de commit → *Revert Changes in Commit* → *Push origin*.

## Accounts

| Dienst | Waarvoor | Wie |
|---|---|---|
| GitHub `ASTROFISIKS/FRONTALstudio` | code (publieke repo) | Paulo (eigenaar), Lenz (collaborator: lezen, schrijven, pushen, mergen) |
| Vercel, project `frontalstudio` | hosting + automatische deploys | account van Paulo |
| Combell | domein frontalstudio.be, DNS, mailbox info@ | Paulo |
| Web3Forms | formulieren → frontalstudiobxl@gmail.com | Paulo |
| Netlify | Mood-apps (moodapp2026, transcendent-piroshki) | Paulo — buiten deze repo |

Wachtwoorden nooit in deze repo: hij is publiek.
