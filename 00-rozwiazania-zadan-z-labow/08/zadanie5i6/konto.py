class Konto:
    ostatni_nr_konta = 1
    oprocentowanie = 0.05
    limit_kwoty = 100
    suma_srodkow = 0

    def __init__(self, wlasciciel, saldo):
        self.__wlasciciel = wlasciciel
        self.__saldo = saldo
        self.__historia: list[int] = []
        Konto.suma_srodkow += saldo

        self.__nr_konta = Konto.ostatni_nr_konta
        Konto.ostatni_nr_konta += 1

    @classmethod
    def promocyjne(cls, wlasciciel):
        return cls(wlasciciel, 50)

    @classmethod
    def zmien_oprocentowanie(nowe):
        Konto.oprocentowanie = nowe

    def nalicz_odsetki(self):
        self.saldo += self.saldo * Konto.oprocentowanie

    @property
    def nr_konta(self):
        return self.__nr_konta

    @property
    def historia(self):
        return self.__historia

    @property
    def wlasciciel(self):
        return self.__wlasciciel

    @wlasciciel.setter
    def wlasciciel(self, nowy):
        if nowy != "":
            self.__wlasciciel = nowy

    @property
    def saldo(self):
        return self.__saldo

    def wplac(self, kwota):
        if self.czy_poprawna_kwota(kwota) and kwota <= Konto.limit_kwoty:
            self.__saldo += kwota
            self.__historia.append(kwota)
            Konto.suma_srodkow += kwota
            return True
        else:
            return False

    def wyplac(self, kwota):
        if self.czy_poprawna_kwota(kwota) and self.saldo - kwota >= 0 and kwota <= Konto.limit_kwoty:
            self.__saldo -= kwota
            self.__historia.append(-kwota)
            Konto.suma_srodkow -= kwota
            return True
        else:
            return False

    def przelew(self, odbiorca: Konto, kwota):
        if self.saldo - kwota >= 0:
            self.wyplac(kwota)
            odbiorca.wplac(kwota)

    @staticmethod
    def czy_poprawna_kwota(kwota):
        return kwota > 0
