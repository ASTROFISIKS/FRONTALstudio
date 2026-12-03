---
name: nieuwe-pagina
description: Maakt een nieuwe pagina voor frontalstudio.be vanuit sjablonen/pagina-sjabloon.html, in de FRONTAL-huisstijl, en zet er desgewenst een map voor op de homepage. Gebruik als Lenz een nieuwe pagina wil maken.
---

# /nieuwe-pagina — een nieuwe pagina in de FRONTAL-stijl

## 1. Vraag wat er nodig is (alles in één bericht)

- **Waarover** gaat de pagina, en wat moet erop staan (titel, tekst, blokken, eventueel een knop of link)?
- **Bestandsnaam**: kleine letters, koppeltekens, geen spaties. Stel er een voor op basis van het onderwerp (bv. `workshops`). Dat wordt `site/workshops.html` en online `frontalstudio.be/workshops`.
- **Label** in de navigatiebalk, in hoofdletters (bv. `WORKSHOPS`).
- **Kleurschema**: `blauw` (zoals contact en masterclasses) of `zwart` (zoals studio).
- **Map op de homepage**? Zo ja: welk label onder de map.

Bestaat `site/<naam>.html` al: stop en vraag een andere naam.

Raad bij een nieuwe pagina een eigen branch aan (`lenz/pagina-<naam>`), zodat Lenz ze eerst als preview kan bekijken. Lenz beslist.

## 2. Pagina maken

1. Kopieer `sjablonen/pagina-sjabloon.html` naar `site/<naam>.html`.
2. Vul alles in wat met `PAS AAN` gemarkeerd is: `<title>`, `meta description`, Open Graph-titel en -beschrijving, het label in de navigatiebalk, de titel en de inhoud.
3. Kleurschema: `<body class="blauw">` of `<body class="zwart">`.
4. Verwijder de voorbeeldblokken die niet nodig zijn. Laat staan: de CSS-variabelen, de grain (`body::after`), de navigatiebalk met `← FRONTALstudio` naar `index.html`, en de media query voor gsm.
5. Gebruik alleen de kleuren en klassen uit het sjabloon. Geen nieuwe kleuren, lettertypes, afgeronde hoeken of schaduwen.
6. Teksten in het Nederlands, kort en direct. Verzin geen inhoud: vraag Lenz wat ontbreekt.

## 3. Map op de homepage (als Lenz dat wil)

In `site/index.html` staan de mappen als `<a class="folder folder--…">`-blokken in `<div class="desktop-area" id="desktopArea">`.

1. Kopieer het blok van een bestaande map die naar een eigen pagina gaat (bv. `folder--studio`).
2. Pas aan: de klasse `folder--<naam>`, `data-page="<naam>"`, `openFolder(this,'<naam>')` en het label in `<span class="folder-label">`.
3. Positie: `style="left:…%;top:…%"`. Bestaande posities: STUDIO 37%/16%, CONTACT 51%/1%, MOOD_app.zip right:25%/top:10%, ARCHIEF right:35%/top:31%, MASTERCLASSES 15%/40%. Kies een vrije plek met minstens 10% afstand en zeg welke.
4. Pas niets anders aan in `index.html`.

## 4. Afronden

- Draai `/controle`.
- Zeg Lenz dat hij de pagina en de homepage bekijkt met Live Server, op desktop en op 390 px, en dat hij de map aanklikt. Overlappen mappen op gsm, verschuif dan de nieuwe map.
- Stel een commit-samenvatting voor: `Nieuwe pagina: <naam>`.
