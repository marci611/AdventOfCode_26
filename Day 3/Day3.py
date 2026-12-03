from pathlib import Path

eingabedatei = Path("Z:\\Python\\AdventOfCode_26\\Day 3\\input.txt")

karte :list = eingabedatei.read_text().split()

hoehe  :int = len(karte)
breite :int = len(karte[0])

anzahl_quadrate :int = 0

for zeile in range(hoehe):
    for spalte in range(breite):

        if karte[zeile][spalte] != "#":
            continue
        
        for groesse in range(1, hoehe):
            if zeile + groesse >= hoehe or spalte + groesse >= breite:
                break

            rechts_oben  = karte[zeile][spalte + groesse]
            links_unten  = karte[zeile + groesse][spalte]
            rechts_unten = karte[zeile + groesse][spalte + groesse]

            if rechts_oben == "#" and links_unten == "#" and rechts_unten == "#":
                anzahl_quadrate += 1

print(f"Anzahl Quadrate: {anzahl_quadrate}")

# ================================================================================
# Part 2
# ================================================================================

# Zuerst die Position (Zeile und Spalte) von jedem Baum in zwei Listen merken
baum_zeilen  :list = []
baum_spalten :list = []

for zeile in range(hoehe):
    for spalte in range(breite):
        if karte[zeile][spalte] == "#":
            baum_zeilen.append(zeile)
            baum_spalten.append(spalte)

anzahl_baeume :int = len(baum_zeilen)
anzahl_quadrate2 :int = 0

# Je zwei Bäume A und B sind eine Seite des Quadrats.
# Von A nach B geht man "schritt_runter" Zeilen nach unten und "schritt_rechts" Spalten nach rechts.
for a in range(anzahl_baeume):
    for b in range(anzahl_baeume):

        schritt_runter = baum_zeilen[b] - baum_zeilen[a]
        schritt_rechts = baum_spalten[b] - baum_spalten[a]

        # Nur Seiten nach rechts bzw. rechts-unten zählen,
        # sonst würde jedes Quadrat 4-mal gezählt werden
        if schritt_runter < 0 or schritt_rechts < 1:
            continue

        # Die Seite um 90 Grad drehen -> so kommt man zu den anderen zwei Ecken
        c_zeile  = baum_zeilen[b] + schritt_rechts
        c_spalte = baum_spalten[b] - schritt_runter
        d_zeile  = baum_zeilen[a] + schritt_rechts
        d_spalte = baum_spalten[a] - schritt_runter

        # Liegen die Ecken C und D noch auf der Karte?
        if c_zeile >= hoehe or d_zeile >= hoehe or c_spalte < 0 or d_spalte < 0:
            continue

        if karte[c_zeile][c_spalte] == "#" and karte[d_zeile][d_spalte] == "#":
            anzahl_quadrate2 += 1

print(f"Anzahl Quadrate Part 2: {anzahl_quadrate2}")
