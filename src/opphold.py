from datetime import date, timedelta


class Opphold:
    def __init__(self, dyr, startdato, sluttdato):
        self.dyr = dyr
        self.startdato = startdato
        self.sluttdato = sluttdato

        def antall_netter(self):
            return (self.sluttdato - self.startdato).days

        def beregn_pris(self):
            pris = self.dyr.pris_per_natt() * self.antall_netter()

        for i in range(self.antall_netter()):
            dato = self.startdato + timedelta(days=i)

            if dato.weekday() == 4 or dato.weekday() == 5 or dato.weekday() == 6:
                pris += 100

        return pris