kitap={"isim":1984,"yazar":"gorge owel","sayfa":300}

araba=dict(marka="tesla",model="model X",yil=2025)

bilgisayar={}
bilgisayar["marka"]="Apple"
bilgisayar["model"]="Macbook Pro"
bilgisayar["islemci"]="M4"
print(bilgisayar)

ogrenci={"isim":"mehmet veysi narin","yas":31,"bolum":"bilgisayar"}
print(ogrenci["isim"])

ogrenci["universite"]="karabük üniversitesi"
print(ogrenci)
print(ogrenci.get("yas","böyle bir veri bulunmamaktadır."))

urunler={"elma":30,"armut":40,"muz":70,"kiraz":60}

print(urunler.keys())
print(urunler.values())

print(urunler.items())
urunler.update({"elma":90,"karpuz":80})

print(urunler)
urunler.pop("muz")

urunler.popitem()
print(urunler)

urunler.clear()
print(urunler)

urunler={"elma":30,"armut":40,"muz":70,"kiraz":60}

kopya=urunler.copy()
meyveler=("muz","portakal","elma")
yeni_sozluk=dict.fromkeys(meyveler,0)

urunler.setdefault("portakla",50)

urunler.setdefault("elma",50)

print(urunler)



