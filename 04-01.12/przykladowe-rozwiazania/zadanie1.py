class Ksiazka:
    def __init__(self, tytul, autor, liczba_stron):
        self.tytul = tytul
        self.autor = autor
        self.liczba_stron = liczba_stron
        self.przeczytana = False

    def oznacz_jako_przeczytana(self):
        self.przeczytana = True

    def opis(self):
        if self.przeczytana:
            przeczytana_string = "Przeczytana"
        else:
            przeczytana_string = "Nieprzeczytana"

        return f"{self.tytul} ({self.autor}, {self.liczba_stron} str. - Status: {przeczytana_string})"

k1 = Ksiazka("Solaris", "Stanisław Lem", 290)
print(k1.opis())
k1.oznacz_jako_przeczytana()
print(k1.opis())