---
name: archief-release
description: Voegt een release (titel, jaar, type, artiesten, cover) toe aan het archief op frontalstudio.be (site/archief.html), ook voor nieuwe artiesten. Gebruik als Lenz een release, single, album of mixtape aan het archief wil toevoegen.
---

# /archief-release — een release toevoegen aan het archief

`site/archief.html` is 8,3 MB omdat alle covers als base64 in het bestand zitten. **Lees het nooit volledig in en print nooit base64.** Alle wijzigingen gebeuren met het script `archief_toevoegen.py` in deze map. Het script past de artiestenlijst (`N`), de covers (`C`), de releases (`D`) en de artiestenrijen in de HTML aan en controleert daarna alles.

## 1. Vraag de gegevens (alles in één bericht)

- **Titel** van de release
- **Jaar** (mag leeg)
- **Type**: Album, Single, Release of Mixtape
- **Artiesten**, in de volgorde waarin ze getoond worden. Schrijf bestaande namen exact zoals in het archief; controleer met:
  ```bash
  grep -o 'const N=\[[^]]*\]' site/archief.html
  ```
  Lijkt een naam op een bestaande (andere hoofdletters, typfout), vraag dan of het dezelfde artiest is.
- **Cover**: het pad naar het beeldbestand. Tip voor Lenz: in de Finder rechtsklik met de Option-toets ingedrukt → *Kopieer … als padnaam*. Of een https-link. Of "dezelfde cover als <andere release>".

## 2. Cover klaarmaken (Mac)

Maak een vierkante JPEG van maximaal 600 px, liefst onder 100 KB:

```bash
sips -s format jpeg -s formatOptions 80 -Z 600 "<pad naar cover>" --out /tmp/frontal-cover.jpg
wc -c < /tmp/frontal-cover.jpg
```

Groter dan 100 000 bytes: herhaal met `formatOptions 70`, dan `60`. Is het beeld niet vierkant, zeg dat tegen Lenz (het archief toont vierkante covers) en vraag of je het mag bijsnijden met `sips -c <kant> <kant>`.

Op Windows of zonder `sips`: gebruik Python met Pillow als dat er is, of vraag Lenz de cover zelf op 600×600 te zetten.

## 3. Eerst een proef

Draai vanuit de map `FRONTALstudio`:

```bash
python3 .claude/skills/archief-release/archief_toevoegen.py \
  --titel "<titel>" --jaar "<jaar of leeg>" --type <Album|Single|Release|Mixtape> \
  --artiesten "<naam 1>, <naam 2>" \
  --cover /tmp/frontal-cover.jpg \
  --proef
```

- Een cover via link: `--cover-url "https://..."` in plaats van `--cover`.
- Een bestaande cover hergebruiken: `--ci <nummer>`. Zoek het nummer met
  `grep -o 't:"<titel van de andere release>"[^}]*' site/archief.html`.
- Geen `python3`? Vraag Lenz om de Xcode Command Line Tools te installeren (de Mac stelt dat zelf voor als je `python3` typt in Terminal), of herschrijf de stap met `perl`. Bewerk het bestand nooit met een tool die het volledig in het gesprek laadt.

Toon Lenz de uitvoer van de proef: titel, artiesten, nieuwe artiesten, covernummer, totalen. Let op meldingen die met `LET OP` beginnen (bv. een release met dezelfde titel).

## 4. Echt uitvoeren

Zegt Lenz "ja": draai hetzelfde commando zonder `--proef`. Het script schrijft het bestand alleen weg als de nacontrole klopt.

## 5. Laten testen

Zeg Lenz:

1. Open `site/archief.html` met Live Server en klik op elke betrokken artiest: de release en de cover moeten verschijnen.
2. Een nieuwe artiest staat alfabetisch in de diagonale lijst.
3. Daarna `/controle`, en committen met bv. `Archief: <artiest> – <titel> toegevoegd`.

## Iets fout gegaan?

Nog niet gecommit: in GitHub Desktop rechtsklik op `site/archief.html` → *Discard Changes*. Dan staat het bestand terug zoals het was.
