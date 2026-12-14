import subprocess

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
    print("Her skal vi registrere dyr.")

    input("\nTrykk Enter for å gå tilbake...")
    hovedmeny()


hovedmeny()