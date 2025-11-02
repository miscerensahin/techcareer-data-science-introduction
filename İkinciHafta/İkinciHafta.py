# FONKSİYONLAR
# def ile fonksiyon tanımlıyoruz.

def selamla():
    print('Merhaba, nasılsın?')

selamla()

# Genelde fonksiyonlar parametre ile kullanılır.
def selamla_isimle(isim):
    print(f"Merhaba {isim}, nasılsın?")

selamla_isimle('Ceren')

def topla(a, b):
    return a + b

print(f"Toplam: {topla(5, 10)}")
print(f"Toplam: {topla(20, 30)}")

c = topla(3, 5)     #fonksiyonu değişkene atadık.
print(f"Toplam: {c}")

# Varsayılan parametre kullanımı
def carp(a, b=2):
    return a * b

print(f"Çarpım: {carp(4, 5)}")
print(f"Çarpım: {carp(7, 8)}")

# b'nin varsayılan değeri 2'dir.
print(f"Çarpım: {carp(4)}")

# Lambda: isimsiz, kullan at fonksiyonlardır.
kare = lambda x: x**2
print(f"Kare: {kare(6)}")

# Notların ortalamasını hesaplayan fonksiyon tanımlayalım:
def ortalama_hesapla(notlar):
    if len(notlar) == 0:
        return 0
    return sum(notlar) / len(notlar)

ogrenci_notlari = [85, 90, 78, 92, 88]
ortalama = ortalama_hesapla(ogrenci_notlari)
print(f"Ortalama Not: {ortalama}")

# Python kütüphanelerini bilmek önemlidir
import math

# pi değerini yazdırmak istersem:
print(math.pi)

# kök alma:
print(math.sqrt(16))

# faktöriyel işlemi:
print(math.factorial(5))

# üs alma:
print(math.pow(2, 3))

import random
sayi = random.randint(1, 100)
print(f"Rastgele sayi: {sayi}")

from datetime import datetime
print("Şu anki tarih ve saat:", datetime.now())
print("Sadece tarih:", datetime.now().date())

# DOSYA İŞLEMLERİ:
# yazma
with open('merhaba.txt', 'w', encoding='utf-8') as denemeprojem:
    denemeprojem.write('Merhaba Dünya!\n')
    denemeprojem.write('Python ile dosya işlemleri.\n')

# okuma:
with open('merhaba.txt', 'r', encoding='utf-8') as denemeprojem:
    print(denemeprojem.read())

# dosyayı with ile açtığında kapatmana gerek kalmıyor, kendisi kapatıyor dosyayı.

import json

kisi = {
    "ad": "Ahmet",
    "soyad": "Yılmaz",
    "yas": 30,
}

# json'da yazma
with open('kisi.json', 'w', encoding='utf-8') as json_dosya:
    json.dump(kisi,json_dosya,ensure_ascii=False,indent=4)     # indent girinti sayısı demek

# Dump fonksiyonu json formatındaki verimi, json dosyasına yazıyor.
# json API'lerde sık sık kullanılıyor.

with open('kisi.json', 'w', encoding='utf-8') as json_dosya:
    json.dump(kisi,json_dosya,ensure_ascii=False,indent=4)

# json'da okuma
with open('kisi.json', 'r', encoding='utf-8') as json_dosya:
    veri = json.load(json_dosya)
    print(veri)

# Load dosya yolu alarak yükleme yapıyor.

# TRY-EXCEPT
try:
    sayi1 = int(input('Birinci sayıyı girin: '))
    sayi2 = int(input('İkinci sayıyı girin: '))
    sonuc = sayi1 / sayi2
    print(f"Sonuç: {sonuc}")
except ZeroDivisionError:
    print("Hata: Bir sayı sıfıra bölünemez.")
except ValueError:
    print("Hata: Lütfen geçerli bir sayı girin.")
except Exception as e:
    print(f"Bilinmeyen bir hata oluştu: {e}")
finally:
    print("Program sona erdi.")

# Dosya okumalarda try-except yapısı:
try:
    with open('olmayan_dosya.txt','r',encoding='utf-8') as dosya:
        icerik = dosya.read()
        print(icerik)
except FileNotFoundError:
    print("Hata: Dosya bulunamadı.")
except Exception as e:
    print(f"Bilinmeyen bir hata oluştu: {e}")
finally:
    print("Dosya okuma işlemi tamamlandı.")

# LIST COMPREHENSION
cift_sayilar = []
for sayi in range(1, 21):
    if sayi % 2 == 0:
        cift_sayilar.append(sayi)

print("Çift sayılar:", cift_sayilar)

# List comprehensionda daha az kodla çalışıyoruz:
cift_sayilar2 = [sayi for sayi in range(1, 21) if sayi % 2 == 0]
print("Çift sayılar:", cift_sayilar2)

kareler = [sayi**2 for sayi in range(1, 11)]
print("Kareler:", kareler)

# Tek-çift ayrımı
tek_cift = ["Çift" if sayi % 2 == 0 else "Tek" for sayi in range(1, 11)]
print("Tek/Çift Ayrımı:", tek_cift)

