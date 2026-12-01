
from pathlib import Path
from collections import Counter

eingabedatei = Path("Z:\\Python\\AdventOfCode_26\\Day 1\\input.txt")

zahlen = []
text = eingabedatei.read_text().split()

for zahl in text:
    zahlen.append(int(zahl))

haeufigkeit = Counter(zahlen)

groesste = haeufigkeit.most_common(3)

print(groesste[0][0] * groesste[1][0] * groesste[2][0])

kleinste = haeufigkeit.most_common()[:-4:-1]

print(kleinste[0][0] * kleinste[1][0] * kleinste[2][0])
