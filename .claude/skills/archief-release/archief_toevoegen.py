#!/usr/bin/env python3
"""Voegt een release toe aan site/archief.html van frontalstudio.be.

Leest het bestand in, past de lijsten N (artiesten), C (covers) en D (releases)
en de artiestenrijen in de HTML aan, controleert alles en schrijft het terug.
Print nooit base64.

Voorbeeld:
  python3 .claude/skills/archief-release/archief_toevoegen.py \
      --titel "Broederlijk Helen" --jaar 2026 --type Album \
      --artiesten "ZLDR" --cover /tmp/cover.jpg --proef

Zonder --proef wordt het bestand echt aangepast.
"""
import argparse
import base64
import html
import json
import os
import re
import sys
import tempfile
import unicodedata

TYPES = ["Album", "Single", "Release", "Mixtape"]
ROW_RE = re.compile(
    r'<div class="artist-row" style="--i:(\d+);--n:(\d+)">'
    r'<button class="artist-btn" data-name="([^"]*)" onclick="selectArtist\(this\)">'
    r'(.*?)</button></div>'
)


def sorteersleutel(naam):
    zonder_accent = unicodedata.normalize("NFKD", naam)
    zonder_accent = "".join(c for c in zonder_accent if not unicodedata.combining(c))
    return zonder_accent.casefold()


def stop(boodschap):
    print("FOUT: " + boodschap)
    sys.exit(1)


def blok(tekst, begin, einde):
    """Geeft (start, stop) van het stuk tussen begin-marker en de eerste einde-marker erna."""
    s = tekst.find(begin)
    if s < 0:
        stop("kon '%s' niet vinden in archief.html" % begin)
    e = tekst.find(einde, s)
    if e < 0:
        stop("kon het einde van '%s' niet vinden" % begin)
    return s, e


def tel_covers(c_blok):
    return sum(1 for regel in c_blok.splitlines() if regel.strip().startswith('"'))


def main():
    p = argparse.ArgumentParser(description="Release toevoegen aan het FRONTAL-archief")
    p.add_argument("--bestand", default="site/archief.html")
    p.add_argument("--titel", required=True)
    p.add_argument("--jaar", default="")
    p.add_argument("--type", required=True, choices=TYPES)
    p.add_argument("--artiesten", required=True,
                   help="komma-gescheiden, in de volgorde waarin ze getoond worden")
    bron = p.add_mutually_exclusive_group(required=True)
    bron.add_argument("--cover", help="pad naar een JPEG of PNG (best 600x600, < 100 KB)")
    bron.add_argument("--cover-url", help="URL van een cover (bv. Spotify)")
    bron.add_argument("--ci", type=int, help="bestaande cover hergebruiken (nummer in C)")
    p.add_argument("--proef", action="store_true", help="niets wegschrijven, alleen tonen")
    a = p.parse_args()

    if not os.path.isfile(a.bestand):
        stop("bestand %s bestaat niet. Draai dit vanuit de map FRONTALstudio." % a.bestand)
    if a.jaar and not re.fullmatch(r"\d{4}", a.jaar):
        stop("jaar moet 4 cijfers zijn of leeg blijven")
    artiesten = [x.strip() for x in a.artiesten.split(",") if x.strip()]
    if not artiesten:
        stop("geen artiesten opgegeven")
    for naam in artiesten:
        if '"' in naam or "<" in naam or ">" in naam:
            stop("ongeldig teken in artiestennaam: %s" % naam)

    with open(a.bestand, encoding="utf-8") as f:
        tekst = f.read()

    # --- N: artiesten ---
    ns, ne = blok(tekst, "const N=[", "];")
    n_oud = json.loads(tekst[ns + len("const N="):ne + 1])
    # --- C: covers ---
    cs, ce = blok(tekst, "const C=[", "\n];")
    aantal_covers = tel_covers(tekst[cs:ce])
    # --- D: releases ---
    ds, de = blok(tekst, "const D={", "\n};")
    d_regels = tekst[ds:de].split("\n")[1:]  # regels na 'const D={'
    d_sleutels = []
    for regel in d_regels:
        m = re.match(r'^"((?:[^"\\]|\\.)*)":\[', regel)
        if m:
            d_sleutels.append(json.loads('"%s"' % m.group(1)))
    # --- rijen ---
    rijen = ROW_RE.findall(tekst)

    # Controle van de beginsituatie
    if len(rijen) != len(n_oud):
        stop("aantal rijen (%d) is niet gelijk aan aantal artiesten in N (%d)" % (len(rijen), len(n_oud)))
    if sorted(d_sleutels) != sorted(n_oud):
        print("LET OP: N en D hebben niet exact dezelfde artiesten. Verschil:",
              sorted(set(n_oud) ^ set(d_sleutels)))

    # Cover bepalen
    nieuwe_cover = None
    if a.ci is not None:
        if not 0 <= a.ci < aantal_covers:
            stop("ci %d bestaat niet (er zijn %d covers, 0 t/m %d)" % (a.ci, aantal_covers, aantal_covers - 1))
        ci = a.ci
    else:
        ci = aantal_covers
        if a.cover:
            with open(a.cover, "rb") as f:
                data = f.read()
            if data[:3] == b"\xff\xd8\xff":
                mime = "jpeg"
            elif data[:8] == b"\x89PNG\r\n\x1a\n":
                mime = "png"
            else:
                stop("cover is geen JPEG of PNG. Zet hem eerst om met sips.")
            kb = len(data) // 1024
            if kb > 300:
                stop("cover is %d KB. Maak hem kleiner (600x600, kwaliteit 70-80)." % kb)
            if kb > 100:
                print("LET OP: cover is %d KB, liefst onder 100 KB." % kb)
            nieuwe_cover = '"data:image/%s;base64,%s"' % (mime, base64.b64encode(data).decode("ascii"))
        else:
            if not a.cover_url.startswith("https://"):
                stop("cover-url moet met https:// beginnen")
            nieuwe_cover = json.dumps(a.cover_url)

    release = "{t:%s,y:%s,tp:%s,ci:%d,a:%s}" % (
        json.dumps(a.titel, ensure_ascii=False),
        json.dumps(a.jaar),
        json.dumps(a.type),
        ci,
        json.dumps(", ".join(artiesten), ensure_ascii=False),
    )

    # Dubbel?
    for regel in d_regels:
        if ("t:%s" % json.dumps(a.titel, ensure_ascii=False)) in regel:
            print("LET OP: er bestaat al een release met de titel '%s'. Controleer of dit geen dubbel is." % a.titel)
            break

    # --- Nieuwe N ---
    n_nieuw = list(n_oud)
    nieuwe_artiesten = []
    for naam in artiesten:
        if naam not in n_nieuw:
            sleutels = [sorteersleutel(x) for x in n_nieuw]
            pos = len(n_nieuw)
            for i, s in enumerate(sleutels):
                if sorteersleutel(naam) < s:
                    pos = i
                    break
            n_nieuw.insert(pos, naam)
            nieuwe_artiesten.append(naam)

    # --- Nieuwe D-regels ---
    d_nieuw = list(d_regels)
    for naam in artiesten:
        sleutel = json.dumps(naam, ensure_ascii=False)
        gevonden = False
        for i, regel in enumerate(d_nieuw):
            if regel.startswith(sleutel + ":["):
                if not regel.endswith("],"):
                    stop("onverwachte opmaak in D bij %s" % naam)
                d_nieuw[i] = regel[:-2] + "," + release + "],"
                gevonden = True
                break
        if not gevonden:
            nieuwe_regel = "%s:[%s]," % (sleutel, release)
            pos = len(d_nieuw)
            for i, regel in enumerate(d_nieuw):
                m = re.match(r'^"((?:[^"\\]|\\.)*)":\[', regel)
                if m and sorteersleutel(naam) < sorteersleutel(json.loads('"%s"' % m.group(1))):
                    pos = i
                    break
            d_nieuw.insert(pos, nieuwe_regel)

    # --- Nieuwe rijen ---
    totaal = len(n_nieuw)
    rij_html = [
        '<div class="artist-row" style="--i:%d;--n:%d"><button class="artist-btn" data-name="%s" '
        'onclick="selectArtist(this)">%s</button></div>' % (i, totaal, html.escape(naam, quote=True), html.escape(naam, quote=False))
        for i, naam in enumerate(n_nieuw)
    ]

    # --- Samenstellen (van achter naar voor zodat posities kloppen) ---
    eerste_rij = ROW_RE.search(tekst)
    laatste_rij = None
    for laatste_rij in ROW_RE.finditer(tekst):
        pass
    rij_start, rij_einde = eerste_rij.start(), laatste_rij.end()
    tussen = tekst[rij_start:rij_einde]
    if len(ROW_RE.sub("", tussen).strip()) != 0:
        stop("de artiestenrijen staan niet aaneengesloten; pas dit met de hand aan")

    nieuw = tekst
    # D
    nieuw = nieuw[:ds] + "\n".join([tekst[ds:de].split("\n")[0]] + d_nieuw) + nieuw[de:]
    # C (staat vóór D)
    if nieuwe_cover is not None:
        nieuw = nieuw[:ce] + ",\n" + nieuwe_cover + nieuw[ce:]
    # N (staat vóór C)
    nieuw = nieuw[:ns] + "const N=" + json.dumps(n_nieuw) + nieuw[ne + 1:]
    # rijen (staan in de HTML vóór het script)
    if rij_einde < ns:
        nieuw = nieuw[:rij_start] + "\n".join(rij_html) + nieuw[rij_einde:]
    else:
        stop("onverwachte volgorde in archief.html (rijen na het script)")

    # --- Nacontrole ---
    ns2, ne2 = blok(nieuw, "const N=[", "];")
    n_check = json.loads(nieuw[ns2 + len("const N="):ne2 + 1])
    cs2, ce2 = blok(nieuw, "const C=[", "\n];")
    c_check = tel_covers(nieuw[cs2:ce2])
    ds2, de2 = blok(nieuw, "const D={", "\n};")
    max_ci = max(int(x) for x in re.findall(r"ci:(\d+)", nieuw[ds2:de2]))
    rijen2 = ROW_RE.findall(nieuw)
    fouten = []
    if len(rijen2) != len(n_check):
        fouten.append("rijen (%d) ≠ artiesten (%d)" % (len(rijen2), len(n_check)))
    if max_ci >= c_check:
        fouten.append("een release wijst naar cover %d, maar er zijn maar %d covers" % (max_ci, c_check))
    if any(int(r[1]) != len(n_check) for r in rijen2):
        fouten.append("--n klopt niet op alle rijen")
    if [int(r[0]) for r in rijen2] != list(range(len(rijen2))):
        fouten.append("--i is niet doorlopend 0..%d" % (len(rijen2) - 1))
    if fouten:
        stop("nacontrole mislukt: " + "; ".join(fouten))

    print("Release:      %s (%s, %s)" % (a.titel, a.type, a.jaar or "geen jaar"))
    print("Artiesten:    %s" % ", ".join(artiesten))
    print("Nieuwe artiesten in de lijst: %s" % (", ".join(nieuwe_artiesten) or "geen"))
    print("Cover:        %s" % ("bestaande cover %d" % ci if nieuwe_cover is None else "nieuw, nummer %d" % ci))
    print("Totaal:       %d artiesten, %d covers" % (len(n_check), c_check))
    print("Grootte:      %.1f MB -> %.1f MB" % (len(tekst.encode()) / 1e6, len(nieuw.encode()) / 1e6))

    if a.proef:
        print("PROEF: niets weggeschreven. Draai opnieuw zonder --proef om op te slaan.")
        return

    map_ = os.path.dirname(os.path.abspath(a.bestand))
    fd, tmp = tempfile.mkstemp(dir=map_, prefix=".archief-", suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
        f.write(nieuw)
    os.replace(tmp, a.bestand)
    print("OK: %s opgeslagen. Bekijk het archief met Live Server en klik op de artiest(en)." % a.bestand)


if __name__ == "__main__":
    main()
