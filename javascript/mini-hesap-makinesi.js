// Mini Hesap Makinesi (Moduler Fonksiyonlar)
const islemler = {
  topla: (a, b) => a + b,
  cikar: (a, b) => a - b,
  carp: (a, b) => a * b,
  bol: (a, b) => (b === 0 ? "Sifira bolunemez" : a / b),
};

console.log("12 + 8 =", islemler.topla(12, 8));
console.log("12 * 4 =", islemler.carp(12, 4));
console.log("10 / 0 =", islemler.bol(10, 0));