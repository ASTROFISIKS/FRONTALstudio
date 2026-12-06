# FRONTALstudio.be — instructies voor Claude

Je werkt aan de website van FRONTAL Studio, een VZW en onafhankelijke muziekstudio aan de Anspachlaan 77, 1000 Brussel (bij de Beurs). Paulo heeft de site gebouwd. Sinds december 2026 is **Lenz** de beheerder: hij onderhoudt de site, past pagina's aan, maakt nieuwe pagina's en werkt de site verder uit, ook in functie van de socials. Lenz beslist zelf; hij hoeft niemand om toestemming te vragen. Hij is geen programmeur.

- Antwoord in het Nederlands, kort en concreet. Zeg vóór je iets verandert welk bestand en welke regels je aanpast.
- Verander alleen wat gevraagd is. Geen "opkuis" of herschrijving ernaast zonder het eerst voor te stellen.
- Leg na elke aanpassing in één of twee zinnen uit wat je deed en hoe Lenz het kan bekijken.
- Bij inhoud die je niet kent (data, prijzen, namen, gear): vraag het aan Lenz, verzin niets.

## Hoe de site in elkaar zit

- Pure HTML/CSS/JS. Geen framework, geen build-stap, geen npm-packages. Hou dat zo, tenzij Lenz bewust anders beslist.
- **Alleen de map `site/` staat live.** `vercel.json` zet `outputDirectory: "site"` en `cleanUrls: true` (dus `/contact` = `site/contact.html`).
- Elke pagina is één zelfstandig bestand: CSS in `<style>`, JS in `<script>`. De bestaande afbeeldingen zitten als base64 in de HTML; laat die zo.
- **Nieuwe afbeeldingen** (foto's, deelafbeeldingen, favicon) komen als apart bestand in `site/beelden/`: JPEG of PNG, maximaal 1600 px breed, liefst onder 300 KB, bestandsnaam in kleine letters met koppeltekens. Link ze relatief (`beelden/studio-1.jpg`). Uitzondering: covers in het archief blijven base64 (`/archief-release`).
- Hosting: Vercel. Elke push naar `main` staat binnen ongeveer een minuut live op frontalstudio.be. Een push naar een andere branch geeft een preview-link, niet live.
- De repo moet **publiek** blijven: op het gratis Vercel-plan gaan commits van Lenz alleen live bij een publieke repo.
- Domein: frontalstudio.be bij Combell, A-records naar Vercel (76.76.21.21). Daar staat ook de mailbox info@frontalstudio.be. DNS nooit aanraken.

## Pagina's in `site/`

| Bestand | Wat | Let op |
|---|---|---|
| `index.html` | Homepage: blauw paneel met 3D-scan (iframe `splat.html`, via `data-src`: laadt automatisch op desktop en gsm, net nadat de rest van de pagina geladen is), titel, tagline EN/NL/FR, "bureaublad" met mappen STUDIO, CONTACT, MOOD_app.zip, ARCHIEF, MASTERCLASSES | Mapposities staan inline (`style="left:37%;top:16%"`). MOOD_app.zip opent https://moodapp2026.netlify.app/ |
| `studio.html` | 3D-scan Studio 1 (`splat.html`) + gear Studio 1, 3D-scan Studio 2 (`splat-studio2.html`) + gear Studio 2, EN/NL/FR | Gear staat als `<span>`-lijst in `.gear-items`. Studio 2 is van Michiel |
| `archief.html` | Diagonale artiestenlijst; klik = releases met covers | 8,3 MB door base64-covers. Nooit volledig inlezen. Gebruik `/archief-release` |
| `contact.html` | Formulier via Web3Forms → frontalstudiobxl@gmail.com, mail, Instagram | Blauwe achtergrond |
| `masterclasses.html` | Beatmaking/Mixing-sessies, €200 cash, formulier via Web3Forms | Data staan in de sessieblokken én in de `<select>` |
| `mood.html` | FRONTAL Mood Radio (NTS-streams) | Live op /mood; gelinkt via de MOOD-map op de homepage |
| `splat.html`, `splat-studio2.html` | SuperSplat-viewer (PlayCanvas, v1.18.4, 2,7 MB) met camerapad en instellingen erin. Laadt de scan uit `3d/studio-1.sog` / `3d/studio-2.sog` | Nooit volledig lezen. Scan vervangen = enkel het `.sog`-bestand vervangen (onder 25 MB). Lichter maken: `npx @playcanvas/splat-transform <in.sog> -F 40% <uit.sog>` (laat de kleurglans/SH staan; zonder GPU duurt de SH-stap lang) |

## Hulpmiddelen in deze repo

- `sjablonen/pagina-sjabloon.html` — startpunt voor elke nieuwe pagina, al in de huisstijl. Staat niet live (alleen `site/` gaat online).
- Commando's in `.claude/skills/`:
  - `/controle` — controleert de wijzigingen vóór een commit.
  - `/nieuwe-pagina` — maakt een nieuwe pagina vanuit het sjabloon, met optionele map op de homepage.
  - `/archief-release` — voegt een release (met cover) toe aan het archief.
  - `/commit-tekst` — stelt de commit-samenvatting voor (en de pull-request-tekst als Lenz op een branch werkt).

## Huisstijl

Dit is de stijl die Paulo bouwde. Hou je eraan. Wil Lenz bewust iets veranderen aan de stijl zelf, zeg dan wat er verandert en pas het daarna overal consequent toe.

- Kleuren (CSS-variabelen, op elke pagina dezelfde):
  `--blue:#3a4ff0; --black:#0a0a0a; --white:#f0f0f0; --white-pure:#fff`. Zwart is altijd `#0a0a0a`, nooit grijsachtig. Enige uitzondering: de gele mapicoontjes op de homepage (`#c8960a`, `#f0c628`, `#f5d44a`).
- Font: `"Nimbus Sans","Nimbus Sans L","Helvetica Neue",Arial,sans-serif`. Het archief-label gebruikt Space Mono; laat dat zo.
- Grain: elke pagina heeft `body::after` met een SVG-ruistextuur op opacity 0.03–0.035. Nieuwe pagina's krijgen die ook.
- Navigatie: vaste balk bovenaan. Links `← FRONTALstudio` (link naar `index.html`), rechts het paginalabel in hoofdletters (font-size 0.5rem, weight 900, letter-spacing 0.2em).
- Titels: weight 900, letter-spacing -0.09em. Kleine labels: hoofdletters, 0.5–0.55rem, letter-spacing 0.15–0.2em.
- Vormen: `border-radius:0`, geen schaduwen, geen gradients, geen emoji, geen icon-libraries, geen stockfoto's.
- Kleurschema per pagina: homepage en studio = zwarte achtergrond. Contact en masterclasses = blauwe achtergrond, zwarte labels, witte titels. Archief = blauw met wit.
- Taal: Nederlands is de basis, maar **elke pagina is drietalig (EN/NL/FR)**. Elke pagina heeft onderaan een `<script>` met een object `T` ({nl:{…},en:{…},fr:{…}}); elementen met `data-i18n="sleutel"` (tekst), `data-i18n-html` (tekst met `<br>`), `data-i18n-ph` (placeholder) krijgen hun tekst daaruit. Nieuwe of gewijzigde tekst: altijd in alle drie de talen in `T`, of vraag Lenz om de vertaling. De taalkeuze wordt onthouden in `localStorage` (`frontal-lang`) over alle pagina's heen. De homepage heeft haar eigen kleinere `T` in het script. Waarden van formulier-opties (`value=`) blijven Nederlands, zodat de mails eenduidig binnenkomen; alleen de zichtbare tekst wordt vertaald.
- Toon: kort, direct, zonder marketingtaal.

## Werkverdeling met GitHub Desktop

- Lenz doet alles wat met GitHub te maken heeft in **GitHub Desktop**: fetch, pull, branch, commit, push. Zo blijft hij zien wat er gebeurt.
- Jij voert **geen** `git commit`, `git push`, `git pull`, `git fetch`, `git checkout`, `git reset`, `git rebase` of `git merge` uit, tenzij Lenz het uitdrukkelijk vraagt.
- Wel toegestaan: `git status`, `git diff`, `git log`, `git branch --show-current`, en `git rm --cached` als een taak het vraagt.
- Kleine aanpassingen mogen rechtstreeks op `main`. Raad voor een grote klus (nieuwe pagina, nieuwe layout, iets verwijderen) een eigen branch aan: dan krijgt Lenz eerst een preview-link en zet hij het zelf live door te mergen.

## Eerst bevestigen bij Lenz

Deze dingen kunnen de site of de inkomsten breken. Doe ze alleen na een expliciet "ja" van Lenz, en zeg vooraf wat het gevolg is:

- `vercel.json` wijzigen.
- De Web3Forms `access_key` of de `action` van de formulieren in `contact.html` en `masterclasses.html` wijzigen.
- `splat*.html` wijzigen of vervangen.
- Prijzen of het e-mailadres frontalstudiobxl@gmail.com wijzigen.
- Een pagina of bestand verwijderen dat live staat.

## Harde regels

- Geen bestanden boven 25 MB toevoegen. GitHub waarschuwt vanaf 50 MB en weigert boven 100 MB.
- Links altijd relatief (`index.html`, `contact.html`). Nooit `file:///`, `localhost` of een pad naar iemands computer (`/Users/...`).
- Deze repo is **publiek**. Nooit wachtwoorden, API-sleutels (behalve de Web3Forms-key die er al staat), telefoonnummers of privégegevens toevoegen.
- Base64-data nooit in het gesprek printen. Grote bestanden (`archief.html`, `splat*.html`) nooit volledig inlezen: zoek gericht met `grep` of bewerk ze met een klein script.
- `.DS_Store` en `.claude/settings.local.json` nooit toevoegen (staan in `.gitignore`).

## Controle vóór elke commit

Draai `/controle`. Daarnaast moet Lenz zelf:

1. De pagina bekijken met Live Server (VS Code) op desktopbreedte én op 390 px breed.
2. Alle links op de aangepaste pagina aanklikken, ook de terugknop.
3. Een commitboodschap in het Nederlands schrijven die zegt wat er veranderd is ("Contact: terugknop naar home gerepareerd"). `/commit-tekst` stelt er een voor.

## Iets terugdraaien

Staat er iets kapot online: in GitHub Desktop → *History* → rechtsklik op de commit die het probleem gaf → *Revert Changes in Commit* → *Push origin*. Binnen een minuut staat de vorige versie terug. Help Lenz daarbij als hij het vraagt.

## Archief: hoe de data werkt (`site/archief.html`)

- `const N=[...]` — artiestennamen, alfabetisch zonder onderscheid hoofd/kleine letters.
- `const C=[...]` — covers, één per regel, elk een `"data:image/...;base64,..."` of een URL. Een release verwijst naar zijn cover met zijn positie (`ci`, telling vanaf 0).
- `const D={...}` — per artiest een lijst releases: `{t:"titel",y:"jaar",tp:"Album|Single|Release|Mixtape",ci:<index in C>,a:"alle artiesten, komma-gescheiden"}`. Een release met meerdere artiesten staat bij elke artiest.
- In de HTML staat per artiest een rij: `<div class="artist-row" style="--i:0;--n:35">`. `--i` = positie (vanaf 0), `--n` = totaal aantal artiesten. Bij een nieuwe artiest alle rijen hernummeren.
- Covers: JPEG, 600×600 px, liefst onder 100 KB.
- Vinyl: klik op een cover = de plaat schuift half uit de hoes en draait (zelfde plaat als de vinyl release-tool: zwart vinyl, groeven, cover als label). Gebeurt automatisch voor elke release, ook nieuwe via `/archief-release`. Code: `.sleeve`, `.vinyl`, `drawVinyl()` onderaan `archief.html`.
- Gebruik `/archief-release`; die beschrijft de veilige werkwijze.

## Oorspronkelijke 3D-scans terugzetten

Op 4 december 2026 zijn de scans vervangen door lichtere versies (17,5/19 MB in `site/3d/`, 40% van de punten). De oorspronkelijke versie (58/60 MB, scan als base64 in `splat.html` en `splat-studio2.html`) is bewaard op de branch `backup/origineel-3d-scans` (op GitHub; lokaal ook als tag `origineel-3d-scans`). Die branch nooit verwijderen of mergen. Vraagt Lenz om de oorspronkelijke scan terug te zetten:

```bash
git fetch origin
git checkout origin/backup/origineel-3d-scans -- site/splat.html site/splat-studio2.html site/index.html
git rm -r --cached site/3d && rm -rf site/3d
```

- Dat zet ook de knop "3D-SCAN LADEN" op gsm terug in `site/index.html` (met 58 MB is automatisch laden op gsm te zwaar). Wil Lenz automatisch laden houden, zet dan alleen `splat.html` en `splat-studio2.html` terug en laat `index.html` staan; zeg hem dat het op gsm traag wordt.
- Let op: `index.html` van de tag is ouder dan latere wijzigingen. Controleer met `git diff origin/backup/origineel-3d-scans HEAD -- site/index.html` of er sindsdien andere wijzigingen in staan en neem die mee.
- Daarna `/controle`, committen ("3D-scans: oorspronkelijke versie teruggezet") en pushen. De oorspronkelijke bronbestanden (.sog) heeft ook Paulo.

## Stand van zaken (3 december 2026)

Opgelost: 3D-scans van 58/60 MB naar 17,5/19 MB (40% van de punten, kleurglans (SH) behouden, apart .sog-bestand in `site/3d/`, zelfde viewer en camerapad), alle pagina's drietalig met taalschakelaar, mappen op de homepage hoger (labels altijd zichtbaar), echte links in de mappen, 404-pagina (`site/404.html`), `robots.txt` en `sitemap.xml`, canonical-links, labels gekoppeld aan formuliervelden, foutmelding bij formulieren, terugknop contact, verlopen masterclass-data (pagina is nu een interesselijst tot er nieuwe data zijn), navigatiebalk archief, favicon + meta description + Open Graph op alle pagina's (`site/beelden/`), `lang="nl"`, homepage-scan niet meer automatisch op gsm, tweede studioscan `loading="lazy"`, oude bestanden verwijderd.

Nog open:
- Masterclasses: nieuwe data invullen zodra ze er zijn (sessieblok + `<select>`).
- `og-frontalstudio-logo.jpg` is de deelafbeelding (F-logo + FRONTALstudio, 1200×630). Een nieuwe versie: geef ze een nieuwe bestandsnaam, anders blijft WhatsApp de oude tonen.
- `mood.html`: Paulo beslist of Mood Radio blijft.


## Archief: refrein-fragmenten (audio)
- Bij elke plaat in `site/archief.html` speelt een fragment van ~30 s (refrein, met fade in/uit) als de vinyl uit de hoes draait. Bestanden: `site/audio/<slug>.mp3` (~0,5 MB, 128k).
- Slug = genormaliseerde `titel + ' ' + artiest(en)` (kleine letters, accenten weg, `-` tussen woorden), bv. `brutaal-zwangere-guy`.
- Alleen slugs in de lijst `var AUDIO=[...]` in archief.html worden afgespeeld; platen zonder fragment draaien stil (de 4 FRONTAL mixtapes en Meetsysteem – Riksa Ka). FBA-single gebruikt hetzelfde fragment als Familie Boven Alles. Nieuw fragment: mp3 in `site/audio/` zetten + slug aan AUDIO toevoegen.
- Fragmenten zijn zelf geconverteerd uit mp3's van YouTube (juridisch grijs gebied; Paulo op de hoogte brengen). Verwijderen = `site/audio/` en de AUDIO-lijst leegmaken, 1 commit.

## Mood Radio (`site/mood.html`) – effecten en admin
- Instellingenpaneel is verborgen voor bezoekers; openen kan met `/mood?admin`.
- Audio-FX (bass/mids/highs): NTS-streams hebben geen CORS, dus een echte AnalyserNode zou stilte lezen en de muziek dempen. Daarom loopt er een gesimuleerde beat (tempo per zender), alleen terwijl er echt muziek speelt.
- Echte analyse schakelt vanzelf aan als ALLE streams `cors: true` hebben of van dezelfde origin zijn (`REAL_ANALYSIS`). Eigen audio hosten of een proxy is daarvoor nodig.
- Vaste logo-badge (`#brand`), Screen Wake Lock en een stream-watchdog (15 s) zorgen dat de pagina de hele dag aan kan staan.
- Nieuwe sliders onder "Audio fx": Reactivity, Aura, Grooves.
- Echte analyse via same-origin proxy: `vercel.json` herschrijft `/nts/<id>` naar de NTS-stream. De pagina test bij het laden of de proxy audio teruggeeft en zet dan de stream-url's om; anders blijft de gesimuleerde beat. Status staat in `<html data-analysis="real|simulated|simulated-fallback">`. LET OP: alle luisteraars lopen daardoor via Vercel (bandwidth ~58 MB per luisteruur per bezoeker). Zie het Vercel-dashboard; verwijder het `rewrites`-blok om terug te gaan naar direct streamen.
- Mood heeft canonical/OG naar frontalstudio.be/mood (`beelden/og-mood.jpg`), een terug-link naar de site, en staat in de sitemap.
- Oude Netlify-kopie: map `netlify-redirect/` (index.html + _redirects) om op Netlify te deployen zodat die naar frontalstudio.be/mood doorstuurt.
