# 11 - Donguler (for & while) ve List Comprehension

sayilar = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Cift sayilarin kareleri (List Comprehension)
cift_kareler = [x ** 2 for x in sayilar if x % 2 == 0]
print("Cift sayilarin kareleri:", cift_kareler)

# While dongusu ile faktoriyel
n = 5
faktoriyel = 1
sayac = 1
while sayac <= n:
    faktoriyel *= sayac
    sayac += 1
print(f"{n}! = {faktoriyel}")