# 13 - Fonksiyonlar, Varsayilan Parametreler ve *args / **kwargs

def kdv_hesapla(fiyat: float, oran: float = 0.20) -> float:
    return round(fiyat * (1 + oran), 2)

def ozet_olustur(baslik: str, *maddeler: str, **meta: str) -> str:
    satirlar = [f"=== {baslik} ==="]
    for i, m in enumerate(maddeler, start=1):
        satirlar.append(f"  {i}. {m}")
    for k, v in meta.items():
        satirlar.append(f"  [{k}]: {v}")
    return "\n".join(satirlar)

print("KDV dahil 100 TL:", kdv_hesapla(100))
print(ozet_olustur("Gunluk Plan", "Kod yaz", "Test et", "Commit at", oncelik="Yuksek"))