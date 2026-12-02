class Prostokat:
    def __init__(self, a, b):
        self.__a = 1
        self.__b = 1

        self.a = a
        self.b = b

    @property
    def a(self):
        return self.__a

    @a.setter
    def a(self, nowa_wartosc):
        if nowa_wartosc > 0:
            self.__a = nowa_wartosc
        else:
            print("Dlugosc boku musi byc dodatnia")

    @property
    def b(self):
        return self.__b

    @b.setter
    def b(self, nowa_wartosc):
        if nowa_wartosc > 0:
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