// Modern ES6+ Dizi Metodlari (map, filter, reduce, find)
const urunler = [
  { ad: "Klavye", fiyat: 1200, stok: 8 },
  { ad: "Mouse", fiyat: 650, stok: 0 },
  { ad: "Monitor", fiyat: 7400, stok: 4 },
  { ad: "Kulaklik", fiyat: 1800, stok: 5 },
];

const stoktakiler = urunler.filter((u) => u.stok > 0);
const isimler = stoktakiler.map((u) => `${u.ad} (${u.fiyat} TL)`);
const toplamDeger = stoktakiler.reduce((acc, u) => acc + u.fiyat * u.stok, 0);

console.log("Stoktakiler:", isimler);
console.log("Toplam stok degeri:", toplamDeger, "TL");