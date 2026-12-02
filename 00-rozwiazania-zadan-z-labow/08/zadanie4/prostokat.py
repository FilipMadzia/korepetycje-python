class Prostokat:
    jednostka = "cm"

    def __init__(self, a, b):
        self.__a = 1
        self.__b = 1

        self.a = a
        self.b = b

    @classmethod
    def zmien_jednostke(cls, nowa):
        Prostokat.jednostka = nowa

    def opis(self):
        return f"{self.pole} {Prostokat.jednostka}^2"

    @classmethod
    def kwadrat(cls, bok):
        return cls(bok, bok)

    @staticmethod
    def czy_poprawny_bok(bok):
        return bok > 0

    @property
    def a(self):
        return self.__a

    @a.setter
    def a(self, nowa_wartosc):
        if self.czy_poprawny_bok(nowa_wartosc):
            self.__a = nowa_wartosc
        else:
            print("Dlugosc boku musi byc dodatnia")

    @property
    def b(self):
        return self.__b

    @b.setter
    def b(self, nowa_wartosc):
        if self.czy_poprawny_bok(nowa_wartosc) > 0:
            self.__b = nowa_wartosc
        else:
            print("Dlugosc boku musi byc dodatnia")

    @property
    def pole(self):
        return self.__a * self.__b

    @property
    def obwod(self):
        return 2 * self.__a + 2 * self.__b

    def czy_kwadrat(self):
        return self.__a == self.__b

    def skaluj(self, k):
        self.a *= k
        self.b *= k
