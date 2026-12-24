yas = (int (input ("Yasinizi Giriniz: " )))
kilo = (float (input("Kilonuzu Giriniz: " )))
boy = (float (input("Boyunuzu Giriniz: " )))
bmi = kilo / (boy ** 2 )

print ("Vicut kitle indeksi:" , round (bmi , 2))

if bmi < 18.5:
    print("zayif. ")

elif 18.5 <= bmi < 24.5:
    print("normal kilo. " )

elif 24.5 <= bmi < 40.5:
    print("kilolu. ")

else:
    print ("fazla kilolu. " )

if yas >= 30:
    print("genç. ")

else:
    print("yasli. " )

idealkilo = 22.5 * ( boy ** 2 )
kilofarki = ( kilo - idealkilo )
if kilofarki > 0:
    print("ideal kilo ya ulaşmak için:" , round (abs(kilofarki) , 2 ) "." )

elif kilofarki < 0:
    print("ideal kilo ya ulaşmak için:"  , round (abs(kilofarki) , 2 ) ". " )
else:
    print("ideal kilo ya ulaşmak için:"  , round (abs(kilofarki) , 2 ) ". ")
