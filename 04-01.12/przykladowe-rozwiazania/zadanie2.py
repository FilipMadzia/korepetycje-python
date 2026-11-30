class KontoBankowe:
    def __init__(self, wlasciciel, saldo=0.0):
        self.wlasciciel = wlasciciel
        self.saldo = saldo

    def wplac(self, kwota):
        if kwota > 0:
            self.saldo += kwota
        else:
            print("Blad: kwota musi byc dodatnia")

    def wyplac(self, kwota):
        if kwota > 0 and kwota <= self.saldo:
            self.saldo -= kwota
        elif kwota <= 0:
            print("Blad: kwota musi byc dodatnia")
        elif kwota > self.saldo:
            print("Blad: brak wystarczajacych srodkow")

    def pokaz_saldo(self):
        print(f"Aktualne saldo: {self.saldo}")

konto = KontoBankowe("Cezary Baryka", 10)
konto.wplac(-100)
konto.wplac(50)
konto.pokaz_saldo()
konto.wyplac(60)
konto.pokaz_saldo()