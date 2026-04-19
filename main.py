from enum import Enum, auto

class Ruxsatlar(Enum):
    READ = auto()
    WRITE = auto()
    DELETE = auto()

class User:
    def __init__(self, ism):
        self.ism = ism
        self.ruxsatlar = set()

    def qo'sh_ruxsat(self, ruxsat):
        self.ruxsatlar.add(ruxsat)

    def olib_tashlash_ruxsat(self, ruxsat):
        self.ruxsatlar.discard(ruxsat)

    def ruxsatlarini_ko'rish(self):
        return self.ruxsatlar

class RuxsatlarTizimi:
    def __init__(self):
        self.ruxsatlar = set()

    def qo'sh_ruxsat(self, ruxsat):
        self.ruxsatlar.add(ruxsat)

    def olib_tashlash_ruxsat(self, ruxsat):
        self.ruxsatlar.discard(ruxsat)

    def ruxsatlarini_ko'rish(self):
        return self.ruxsatlar

user = User("Ali")
ruxsatlar_tizimi = RuxsatlarTizimi()

ruxsatlar_tizimi.qo'sh_ruxsat(Ruxsatlar.READ)
ruxsatlar_tizimi.qo'sh_ruxsat(Ruxsatlar.WRITE)

user.qo'sh_ruxsat(Ruxsatlar.READ)

print(user.ruxsatlarini_ko'rish())  # {Ruxsatlar.READ}
print(ruxsatlar_tizimi.ruxsatlarini_ko'rish())  # {Ruxsatlar.READ, Ruxsatlar.WRITE}
```

Kodda Enum klasi orqali ruxsatlar turi yaratildi. User va RuxsatlarTizimi klasslari yaratildi. User klassida ruxsatlar qo'shish, olib tashlash va ko'rish metodlari mavjud. RuxsatlarTizimi klassida ham ruxsatlar qo'shish, olib tashlash va ko'rish metodlari mavjud.
