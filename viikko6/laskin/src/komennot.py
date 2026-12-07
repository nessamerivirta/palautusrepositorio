class Summa:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote

    def suorita(self):
        arvo = 0

        try:
            arvo = int(self._lue_syote())
        except ValueError:
            pass

        self._sovelluslogiikka.plus(arvo)


class Erotus:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote

    def suorita(self):
        arvo = 0

        try:
            arvo = int(self._lue_syote())
        except ValueError:
            pass

        self._sovelluslogiikka.miinus(arvo)


class Nollaus:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka

    def suorita(self):
        self._sovelluslogiikka.nollaa()


class Kumoa:
    def suorita(self):
        pass