# AI-BRUK: Koden er skrevet for hånd, men jeg har brukt ki for å guide meg i prossessen. jeg har også brukt ki for å rette opp i smpfeil.

import subprocess
from src.dyr import Hund, Katt, Kanin
import json

try:
    with open("data/dyr.json", "r", encoding="utf-8") as fil:
        dyr_liste = json.load(fil)
except FileNotFoundError:
    dyr_liste = []

def hovedmeny():
    subprocess.run(["cmd", "/c", "cls"])

    print("=== DYREPENSJONAT ===")
    print("1. Registrer dyr")
    print("2. Book opphold")
    print("3. Avslutt")

    valg = input("Velg: ")

    if valg == "1":
        registrer_dyr()
    elif valg == "2":
        print("Her kommer booking!")
        input("\nTrykk Enter for å gå tilbake...")
        hovedmeny()
    elif valg == "3":
        print("Avslutter programmet.")
    else:
        print("Ugyldig valg!")
        input("Trykk Enter...")
        hovedmeny()


def registrer_dyr():
    subprocess.run(["cmd", "/c", "cls"])

    print("=== REGISTRER DYR ===")
    navn = input("Navn på dyret: ")
    alder = input("Alder på dyret: ")
    eier_navn = input("Navn på eier: ")
    eier_telefon = input("Telefonnummer til eier: ")

    print("Dyret er registrert!")
    dyr_liste.append((navn, alder, eier_navn, eier_telefon))
    with open("data/dyr.json", "w", encoding="utf-8") as fil:
        json.dump(dyr_liste, fil, ensure_ascii=False, indent=4)

    input("\nTrykk Enter for å gå tilbake...")
    hovedmeny()

hovedmeny()
