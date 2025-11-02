print('Hello, welcome to the application!')
sayi = 36
ondalik = 3.14
metin = 'Merhaba Dünya'
dogru_mu = True

print(type(sayi))
print(type(ondalik))
print(type(metin))
print(type(dogru_mu))

#Kullandığımız değişkenler operant, işlemler operatörlerdir.

a = 36
b = 23
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)     #tam bölme
print(a % b)      #mod alma (kalan kısmı)
print(a ** b)     #üs alma

ad = 'ceren'
soyad = 'sahin'

tam_ad = ad + ' ' + soyad
print(tam_ad)

metin = 'Python Programlama'
print(metin.lower())
print(metin.upper())
print(metin.replace('Python', 'Java'))

print(f'Merhaba benim adım {ad} soyadım ise {soyad}')     #f string

yas = 20
if yas < 18:
    print('Reşit değilsiniz.')
elif yas < 65:
    print('Reşitsiniz.')
else:
    print('Emeklisiniz.')

for i in range(5):          #indexler 0'dan başlar.
    print('Merhaba', i)     # 0 1 2 3 4

meyveler = ['elma', 'armut', 'muz']
for meyve in meyveler:
    print(meyve)

sayi = 0
while sayi < 5:
    print('Sayi:', sayi)
    sayi += 1

#While kullanırken limit belirle ki program sonsuz döngüye girmesin.
#Sonsuz döngüyü ctrl + c ile durdurabilirsin.

for sayi in range(1, 21):
    if sayi % 2 == 0:
        print(f'{sayi} çifttir.')
    else:
        print(f'{sayi} tektir.')

#Kaçar kaçar artacağını belirlemek için:
for i in range(1, 10, 2):
    print('Merhaba', i)

#DİZİLER
# 1-) LİSTE
notlar = [85, 90, 'ceren', 78, 92, 88]
print(type(notlar))

print('Notlar:', notlar)
notlar.append(45)     #değer ekleme
print(notlar)

notlar.remove(78)     #değer silme
print(notlar)

print(len(notlar))
print(notlar[3])

notlar.remove('ceren')
notlar.sort()
notlar

# 2-) SÖZLÜK
ogrenci = {                #sözlük json'da veri tutmada kullanılıyor.
    'ad':'Ceren',
    'soyad':'Şahin',
    'yas':23
}

print(ogrenci['ad'])

# 3-) TUPLE
koordinat = (10, 20)
print(type(koordinat))
print(koordinat[0])

# 4-) SET
benzersiz_kume = {1,2,3,4,2,1,6,8,43,1,3,4}
print(benzersiz_kume)

#Diziler kısmı önemliydi.

