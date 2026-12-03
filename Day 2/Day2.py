from pathlib import Path

eingabedatei = Path("Z:\\Python\\AdventOfCode_26\\Day 2\\input.txt")

programm :str = eingabedatei.read_text().strip()

farben :str = "roygbv"

position :int = 0       
gesamt   :int = 0      

for ziel in programm:

    position += 1
    gesamt += 1
    if position == 6:       
        position = 0

    while farben[position] != ziel:
        position += 1
        gesamt += 1
        if position == 6:
            position = 0

# Ergebnis ausgeben
print(f"Gesamtdistanz: {gesamt}")

anzahl :list = [0, 0, 0, 0, 0, 0]

for zeichen in programm:
    for i in range(6):
        if farben[i] == zeichen:
            anzahl[i] += 1

position2 :int = 0
gesamt2   :int = 0

for schritt in range(len(programm)):
    for distanz in range(6, 0, -1):
        ziel_index = position2 + distanz
        if ziel_index >= 6:
            ziel_index -= 6

        if anzahl[ziel_index] > 0:
            anzahl[ziel_index] -= 1
            gesamt2 += distanz
            position2 = ziel_index
            break

print(f"Gesamtdistanz Part 2: {gesamt2}")
