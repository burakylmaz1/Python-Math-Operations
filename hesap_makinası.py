print("""********************
Hesap Makinası

1.Toplama İşlemi

2.Çıkarma İşlemi

3.Çarpma İşlemi

4.Bölme İşlemi
********************
""")

a=int(input("Birinci Sayı: "))
b=int(input("İkinci Sayı: "))


işlem=input("İşlem giriniz:")




if işlem=="1":
    print("{} ile {} toplamı {} dır.".format(a,b,a+b))
elif işlem=="2":
    print("{} ile {} farkı {} dır.".format(a,b,a-b))
elif işlem=="3":
    print("{} ile {} çarpımı {} dır.".format(a,b,a * b))
elif işlem=="4":
    print("{} ile {} bölümü {} dır.".format(a,b,a / b))
else:
    print("Geçersiz İşlem!!")
