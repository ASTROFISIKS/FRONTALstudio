# FRONTALstudio.be

Website van FRONTAL Studio VZW, onafhankelijke muziekstudio in Brussel (Anspachlaan 77, 1000 Brussel).
Live op **https://frontalstudio.be**.

Gebouwd door Paulo Rietjens, beheerd door Lenz Adriaens.

## Hoe het werkt

- Pure HTML, CSS en JavaScript, geen build-stap. Wat in `site/` staat, staat online.
- Hosting op Vercel (`vercel.json`: `outputDirectory: "site"`, `cleanUrls: true`).
- Push naar `main` zet live. Een andere branch krijgt een preview-link.
- Formulieren (contact, masterclasses) via Web3Forms naar frontalstudiobxl@gmail.com.
- Domein bij Combell, A-records wijzen naar Vercel.

## Structuur

- `site/` de website: `index`, `studio`, `archief`, `masterclasses`, `contact`, `mood`, `beat`
- `site/audio/` refrein-fragmenten voor het archief
- `site/beelden/` afbeeldingen en iconen
- `site/3d/` 3D-scans van de studio
- `netlify-redirect/` doorverwijzing van het oude domein

## Huisstijl

Zwart `#0a0a0a`, blauw `#3a4ff0`, Nimbus Sans, geen afgeronde hoeken, schaduwen of emoji. Elke pagina is beschikbaar in NL, EN en FR.
