class Instrument:
    def __init__(self, name):
        self.name = name

    def play(self):
        return "Общее действие"


class Piano(Instrument):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def play(self):
        return "Динь"

class Drum(Instrument):
    def play(self):
        return "Бум"

first = Piano("Пианино 1", "белое")
second = Drum("Барабан 1")

for instrument in (first, second):
    print(instrument.name, instrument.play())

print(first.color)