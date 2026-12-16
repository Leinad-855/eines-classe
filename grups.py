import argparse
import random
import math

persones = []

f = open("alumnes_exemple.txt", 'r')
for line in f:
    if line == "":
        continue
    else:
        persones.append(line.replace('\n', ""))
f.close()

parser = argparse.ArgumentParser()
parser.add_argument("-m", "--mida", type=int, help="Crea grups amb el nombre d'integrants establerts")
parser.add_argument("-g", "--grups", type=int, help="Crea el nombre de grups establerts")
parser.add_argument("--llavor", type=int, help="Modifica la llavor per que els resultats no siguin aleatoris")
args = parser.parse_args()

if args.llavor != None:
    random.seed(args.llavor)

def _crear_grups(mida: int, ngrups: int):
    npersones = len(persones)        

    if mida == None:
        mida = math.ceil(npersones / ngrups)             #math.ceil redondea hasta el número más grande en caso de decimal
    else:
        ngrups = math.ceil(npersones / mida)  

    grups = []

    for _ in range(0, ngrups):                              #Crea grupos según el número de grupos 
        grup = []
    
        for i in range(mida):                               #Añade integrantes aleatorios a un grupo hasta 
            if len(persones) == 0:                          #la medida establecida
                continue

            n = random.randrange(0, len(persones))
            grup.append(persones[n])
            persones.pop(n)

        grups.append(grup)

    while max(len(g) for g in grups) - min(len(g) for g in grups) > 1:      #Nivela los grupos para que tengan
        largest_grup = max(grups, key=len)                                  #el mismo número de integrantes con una
        shortest_grup = min(grups, key=len)                                 # diferéncia de 1 persona 
    
        shortest_grup.append(largest_grup.pop())

    p = 0
    for i in grups:
        p += 1
        print(f"Grup {p}: {i}")

if args.mida != None:
    _crear_grups(args.mida, None)
elif args.grups != None:
    _crear_grups(None, args.grups)