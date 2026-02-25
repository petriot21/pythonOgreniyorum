dersler=("ingilizce","Türkçe","Matematik")
ogrenci_veritabanı={}

kayitli_numaralar=set()

sinif_toplam_puan=0.0
sinif_toplam_not_adedi=0
ders_toplam_puan={"ingilizce":0.0,"Türkçe":0.0,"Matematik":0.0}
ders_not_adedi={"ingilizce":0,"Türkçe":0,"Matematik":0}

print("---YENİ ÖĞRENCİ KAYDI---")

print("Sistemde kayıtlı öğrenci sayısı:",len(ogrenci_veritabanı))

ogrenci_adi=input("öğrenci adı: ")
ogrenci_soyadi=input("öğreci soyadı: ")
ogrenci_numarasi=input("Öğrenci numarası: ")

numara_gecerli_mi=(len(ogrenci_numarasi.strip())>0) and (ogrenci_numarasi not in kayitli_numaralar)

numara_gecersiz_aksiyon=(
    "print('geçersiz numara, tekrar kullannılamaz');"
    "ogrenci_numarasi=ogrenci_numarasi=input('Öğrenci numarası: ');"
    "numara_gecerli_mi=(len(ogrenci_numarasi.strip())>0) and (ogrenci_numarasi not in kayitli_numaralar);"
    "exec(numara_secim_komutlari[int(numara_gecerli_mi)])"
)
numara_gecerli_aksiyon=kayitli_numaralar.add(ogrenci_numarasi)
numara_secim_komutlari=(numara_gecersiz_aksiyon,numara_gecerli_aksiyon)
exec("numara_secim_komutlari[int(numara_gecerli_mi)]")



ingilizce_girdi=int(input("ingilizce notu(0-100): "))

ingilizce_gecerli_mi=(ingilizce_girdi>=0)and(ingilizce_girdi<=100)

ingilizce_gecersiz_aksiyon=(
    "print('geçersiz! notlar 0-100 arasında olmalı');"
    "ingilizce_girdi=int(input('ingilizce notu(0-100): '));"
    "ingilizce_gecerli_mi=(ingilizce_girdi>=0)and(ingilizce_girdi<=100);"

    "exec(ingilizce_secim_komutlari[int(ingilizce_gecerli_mi)])"
)

ingilizce_gecerli_aksiyon="ingilizce_notu=ingilizce_girdi"
ingilizce_secim_komutlari=(ingilizce_gecersiz_aksiyon,ingilizce_gecerli_aksiyon)
exec(ingilizce_secim_komutlari[int(ingilizce_gecerli_mi)])




turkce_girdi=int(input("Türkçe notu(0-100): "))

turkce_gecerli_mi=(turkce_girdi>=0)and(turkce_girdi<=100)

turkce_gecersiz_aksiyon=(
    "print('geçersiz! notlar 0-100 arasında olmalı');"
    "turkce_girdi=int(input('turkçe notu(0-100): '));"
    "turkce_gecerli_mi=(turkce_girdi>=0)and(turkce_girdi<=100);"

    "exec(turkce_secim_komutlari[int(turkce_gecerli_mi)])"
)

turkce_gecerli_aksiyon="turkce_notu=turkce_girdi"
turkce_secim_komutlari=(turkce_gecersiz_aksiyon,turkce_gecerli_aksiyon)
exec(turkce_secim_komutlari[int(turkce_gecerli_mi)])





matematik_girdi=int(input("matematik notu(0-100): "))

matematik_gecerli_mi=(matematik_girdi>=0)and(matematik_girdi<=100)

matematik_gecersiz_aksiyon=(
    "print('geçersiz! notlar 0-100 arasında olmalı');"
    "matematik_girdi=int(input('matematik notu(0-100): '));"
    "matematik_gecerli_mi=(matematik_girdi>=0)and(matematik_girdi<=100);"

    "exec(matematik_secim_komutlari[int(matematik_gecerli_mi)])"
)

matematik_gecerli_aksiyon="matematik_notu=matematik_girdi"
matematik_secim_komutlari=(matematik_gecersiz_aksiyon,matematik_gecerli_aksiyon)
exec(matematik_secim_komutlari[int(matematik_gecerli_mi)])


ogrenci_notlari={
    "ingilizce":ingilizce_notu,
    "Türkçe":turkce_notu,
    "Matematik":matematik_notu
    }

ogrenci_ortalama=(matematik_notu+turkce_notu+ingilizce_notu)/3

gecme_esigi=50

gecti_mi=ogrenci_ortalama>=gecme_esigi

ogrenci_kaydi={
    "adı":ogrenci_adi,
    "soyadı":ogrenci_soyadi,
    "tam_ad":ogrenci_adi+" "+ogrenci_soyadi,
    "notlar":ogrenci_notlari,
    "durum":gecti_mi
}
ogrenci_veritabanı[ogrenci_numarasi]=ogrenci_kaydi
sinif_toplam_puan=sinif_toplam_puan+(ingilizce_notu+turkce_notu+matematik_notu)

sinif_toplam_not_adedi=sinif_toplam_not_adedi+3
ders_toplam_puan["ingilizce"]=ders_toplam_puan["ingilizce"]+ingilizce_notu
ders_toplam_puan["Matematik"]=ders_toplam_puan["Matematik"]+matematik_notu
ders_toplam_puan["Türkçe"]=ders_toplam_puan["Türkçe"]+turkce_notu

ders_not_adedi["ingilizce"] += 1
ders_not_adedi["Türkçe"] += 1
ders_not_adedi["Matematik"] += 1

print("öğrenci başarıyla kaydedildi")
print("ad-soyad : ",ogrenci_kaydi["tam_ad"])
print("öğreci numarası: ",ogrenci_numarasi)
print("ortalaması: ",round(ogrenci_ortalama,2))
print("geçme durumu: ",gecti_mi and "geçti" or "geçemedi")
print("sistemdeki öğrenci sayısı: ",len(ogrenci_veritabanı))

sinif_ortalama=sinif_toplam_puan/sinif_toplam_not_adedi
print("sınıf notortalaması : ",round(sinif_ortalama))

ingilizce_ortlama=ders_toplam_puan["ingilizce"] / ders_not_adedi["ingilizce"]
print("ingilizce notortalaması",round(ingilizce_ortlama))


turkce_ortlama=ders_toplam_puan["Türkçe"] / ders_not_adedi["Türkçe"]
print("Türkçe notortalaması",round(turkce_ortlama))


matematik_ortlama=ders_toplam_puan["Matematik"] / ders_not_adedi["Matematik"]
print("Matematik not ortalaması",round(matematik_ortlama))








    
