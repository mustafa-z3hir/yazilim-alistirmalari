// Destructuring, Spread ve Rest Operatorleri
const kullanici = {
  ad: "Mustafa",
  rol: "Full-Stack Developer",
  yetenekler: ["JavaScript", "TypeScript", "Python", "Go"],
};

const { ad, rol, yetenekler } = kullanici;
const guncelKullanici = { ...kullanici, aktif: true };
const [ilkYetenek, ...digerleri] = yetenekler;

console.log(`${ad} - ${rol}`);
console.log("Ilk yetenek:", ilkYetenek, "| Digerleri:", digerleri);
console.log("Guncel obje:", guncelKullanici);