# 15 - Nesne Yonelimli Programlama (OOP - Class & Inheritance)

class Arac:
    def __init__(self, marka: str, model: str, yil: int):
        self.marka = marka
        self.model = model
        self.yil = yil

    def bilgi(self) -> str:
        return f"{self.yil} {self.marka} {self.model}"

class ElektrikliArac(Arac):
    def __init__(self, marka: str, model: str, yil: int, menzil_km: int):
        super().__init__(marka, model, yil)
        self.menzil_km = menzil_km

    def bilgi(self) -> str:
        return f"{super().bilgi()} (Elektrikli - {self.menzil_km} km menzil)"

arac = ElektrikliArac("Togg", "T10X", 2026, 523)
print(arac.bilgi())