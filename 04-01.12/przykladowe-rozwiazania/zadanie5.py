class Termostat:
    def __init__(self, temperatura=20.0):
        self._temperatura = temperatura

    @property
    def temperatura(self):
        return self._temperatura

    @temperatura.setter
    def temperatura(self, nowa_temperatura):
        if nowa_temperatura >= 10.0 and nowa_temperatura <= 30.0:
            self._temperatura = nowa_temperatura
        else:
            print("Blad: temperatura poza zakresem")

    @property
    def temperatura_fahrenheit(self):
        return self._temperatura * 1.8 + 32

t = Termostat()

print(t.temperatura)

t.temperatura = 45.0
t.temperatura = 15.0

print(t.temperatura)
print(t.temperatura_fahrenheit)