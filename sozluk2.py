ogrenci={

    "isim":"ayşe",
    "yas":22,
    "notlar":{"matematik":100,"fizik":75,"kimya":87}
}
print(ogrenci["notlar"]["matematik"])

print(ogrenci.get("notlar"))


baskentler={"türkiye":"ankara","almanya":"berlin","iran":"tahran"}

print("fransa" in baskentler)

doviz={"USD":43.7,"EUR":50.5,"GBP":60}
birimler=list(doviz.keys())
kurlar=list(doviz.values())
print(birimler,kurlar)

kareler={x:x**2 for x in [1,2,3,4,5]}
print(kareler)
