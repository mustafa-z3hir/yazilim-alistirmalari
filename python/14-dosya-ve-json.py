# 14 - JSON Dosya Okuma / Yazma ve Hata Yonetimi (try/except)
import json
from pathlib import Path

veri = {
    "proje": "Yazilim Alistirmalari",
    "dil": "Python",
    "tamamlanan": 14,
}

dosya = Path("ornek_veri.json")

try:
    dosya.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
    okunan = json.loads(dosya.read_text(encoding="utf-8"))
    print("Okunan JSON:", okunan)
finally:
    if dosya.exists():
        dosya.unlink()