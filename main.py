""" 
INSTRUMENTU UN TEHNIKAS NOMA 
"""

class Noma:
    def __init__(self, produkts, nomatajs, sakuma_dat, beigu_dat):
        self.produkts = produkts
        self.nomatajs = nomatajs
        self.sakuma_dat = sakuma_dat
        self.beigu_dat = beigu_dat
        self.cena = None

    def atlikusais_laiks(self):
        ...

    def cena_kopa(self):
        ...

class Nomatajs:
    def __init__(self, vards, uzvards, pk, tel_nr):
        self.vards = vards
        self.uzvards = uzvards
        self.pk = pk
        self.tel_nr = tel_nr

    def info_print(self):
        ...

    def __repr__(self):
        return f"{self.vards} {self.uzvards}"

class Produkts:
    def __init__(self, kategorija, nosaukums, raksturojums, pieejams):
        self.kategorija = kategorija
        self.nosaukums = nosaukums
        self.raksturojums = raksturojums
        self.pieejams = pieejams

    def info_print(self):
        ...

