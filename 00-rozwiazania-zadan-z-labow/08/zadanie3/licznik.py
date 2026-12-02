class Licznik:
    liczba_licznikow = 0
    MAKS = 100

    def __init__(self, wartosc_poczatkowa = 0):
        self.wartosc_poczatkowa = wartosc_poczatkowa
        self.__wartosc = wartosc_poczatkowa

        Licznik.liczba_licznikow += 1

    @property
    def wartosc(self):
        return self.__wartosc

    def zwieksz(self, krok = 1):
        self.__wartosc += krok

        if self.__wartosc > Licznik.MAKS:
            self.__wartosc = Licznik.MAKS

    def zmniejsz(self, krok = 1):
        self.__wartosc -= krok

        if self.__wartosc < 0:
            self.__wartosc = 0

    def pokaz(self):
        print(self.__wartosc)

    def resetuj(self):
        self.__wartosc = self.wartosc_poczatkowa