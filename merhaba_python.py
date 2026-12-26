# İlk Python denemesi: selamlama ve çarpım tablosu

isim = input("Adın ne? ")
print(f"Merhaba {isim}, Python dünyasına hoş geldin!")

cevap = input("Hangi sayının çarpım tablosunu görmek istersin? ")

if cevap.isdecimal():
    sayi = int(cevap)
    for i in range(1, 11):
        print(f"{sayi} x {i} = {sayi * i}")
else:
    print("Lütfen 5 gibi bir tam sayı yaz.")
