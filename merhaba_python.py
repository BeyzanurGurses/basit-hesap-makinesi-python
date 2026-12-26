def hesap_makinesi():

  while True:
    islem = input("Yapmak istediğiniz işlemi seçin (+, -, *, /) veya çıkmak için 'q' tuşuna basın: ")
    if islem.lower() == 'q':
        break
    
    if islem not in ['+', '-', '*', '/']:
        print("Geçersiz işlem. Lütfen geçerli bir işlem seçin.")
        continue
    
    try:
        a= float(input("Birinci sayıyı girin: "))
        b= float(input("İkinci sayıyı girin: "))   
    except ValueError:
        print("Geçersiz sayı. Lütfen geçerli bir sayı girin.")
        continue
    
    if islem == '+':
       print("Sonuç: ", a + b)
    elif islem == '-':
         print("Sonuç: ", a - b)
    elif islem == '*':
         print("Sonuç: ", a * b)
    elif islem == '/':
        if b == 0:
            print("Hata: Bir sayıyı sıfıra bölemezsiniz.")
        else:
            print("Sonuç: ", a / b)
            
            
hesap_makinesi()