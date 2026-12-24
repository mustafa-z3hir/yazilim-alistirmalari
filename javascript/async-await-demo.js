// Async / Await ve Promise Kullanimi
const bekle = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function sahteApiCagrisi(id) {
  await bekle(300);
  if (id <= 0) throw new Error("Gecersiz ID");
  return { id, baslik: "Async Veri Basariyla Yuklendi", durum: "OK" };
}

async function calistir() {
  try {
    const sonuc = await sahteApiCagrisi(42);
    console.log("Sonuc:", sonuc);
  } catch (err) {
    console.error("Hata:", err.message);
  }
}

calistir();