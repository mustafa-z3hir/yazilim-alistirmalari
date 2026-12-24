# 12 - Listeler, Sozlukler (Dict) ve Kumeler (Set)

ogrenciler = [
    {"ad": "Ali", "notlar": [80, 90, 85]},
    {"ad": "Ayse", "notlar": [95, 92, 98]},
    {"ad": "Mehmet", "notlar": [70, 65, 75]},
]

for ogr in ogrenciler:
    ort = sum(ogr["notlar"]) / len(ogr["notlar"])
    durum = "Gecti" if ort >= 70 else "Kaldi"
    print(f"{ogr['ad']:<10} | Ortalama: {ort:.1f} | Durum: {durum}")

# Tekrarsiz etiketler (Set)
etiketler = ["python", "web", "python", "ai", "web"]
print("Benzersiz etiketler:", sorted(set(etiketler)))