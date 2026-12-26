import argparse
import random
import math
from pathlib import Path

def llegir_fitxer(ruta_fitxer: str | Path) -> list[str]:
    ruta = Path(ruta_fitxer)
    persones = []
    f = open(ruta, 'r')

    for line in f:
        if line == "":
            continue
        else:
            persones.append(line.replace('\n', ""))
    f.close()

    return persones

def crear_grups(persones: list[str], mida: int, ngrups: int, llavor: int) -> list[list[str]]:
    npersones = len(persones)        
    random.seed(llavor)
    grups = []

    #Per evitar errors:
    if mida == 0:
        print("No es poden fer grups de 0 persones")
        return grups
    elif ngrups == 0:
        print("No es poden fer 0 grups")
        return grups
    
    if npersones == 0:
        print("El fitxer està buit, no es poden fer el grups")
        return grups


    if mida == None:
        mida = math.ceil(npersones / ngrups)             #math.ceil redondea hasta el número más grande en caso de decimal
    else:
        ngrups = math.ceil(npersones / mida)  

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

    return grups

def conf_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("fitxer", help="Ruta al fitxer de text amb els noms (un per línia).")
    parser.add_argument("-m", "--mida", type=int, help="Crea grups amb el nombre d'integrants establerts")
    parser.add_argument("-g", "--grups", type=int, help="Crea el nombre de grups establerts")
    parser.add_argument("--llavor", type=int, help="Modifica la llavor per que els resultats no siguin aleatoris")

    return parser.parse_args()

def main():
    args = conf_arguments()
    persones = llegir_fitxer(args.fitxer)
    grups = crear_grups(persones, args.mida, args.grups, args.llavor)

    for i, grup in enumerate(grups, start=1):
        print(f"Grup {i} ({len(grup)}): {', '.join(grup)}")

if __name__ == "__main__":
    main()