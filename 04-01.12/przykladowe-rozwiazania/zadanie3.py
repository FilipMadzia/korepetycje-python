class Gracz:
    liczba_graczy = 0

    def __init__(self, nick, klasa_postaci):
        self.nick = nick
        self.klasa_postaci = klasa_postaci
        Gracz.liczba_graczy += 1

    def usun_z_gry(self):
        Gracz.liczba_graczy -= 1

g1 = Gracz("YellowBall", "Mag")
g2 = Gracz("BrightDog", "Wojownik")
g3 = Gracz("FunnySeven", "Rycerz")

print(Gracz.liczba_graczy)

g2.usun_z_gry()

print(Gracz.liczba_graczy)