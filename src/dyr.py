# AI-BRUK: Koden er skrevet for hånd, men jeg har brukt ki for å guide meg i prossessen.

class Dyr:
    def __init__(self, navn, alder, eier_navn, eier_telefon):
        self.navn = navn
        self.alder = alder
        self.eier_navn = eier_navn
        self.eier_telefon = eier_telefon

    def pris_per_natt(self):
        return 200


class Hund(Dyr):
    def pris_per_natt(self):
        return 500


class Katt(Dyr):
    def pris_per_natt(self):
        return 225


class Kanin(Dyr):
    def pris_per_natt(self):
        return 150