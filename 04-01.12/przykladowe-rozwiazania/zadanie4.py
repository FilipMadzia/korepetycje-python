class Produkt:
    def __init__(self, nazwa, cena_netto):
        self.nazwa = nazwa
        self.cena_netto = cena_netto

    @staticmethod
    def oblicz_brutto(cena_netto, stawka_vat=0.23):
        return cena_netto + cena_netto * stawka_vat

    @classmethod
    def z_tekstu(cls, tekst):
        nazwa, cena = tekst.split(";")
        return cls(nazwa, float(cena))

p1 = Produkt.z_tekstu("Mysz bezprzewodowa;150.00")
print(p1.nazwa, Produkt.oblicz_brutto(p1.cena_netto))