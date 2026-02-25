backed_moduller={"python","Django","postegroSQL","redis"}
cloud_enteg={"python","AWS","GCP","redis"}

tum_ekipman=backed_moduller.union(cloud_enteg)

tum_ekipman2=backed_moduller|cloud_enteg
print(tum_ekipman)
print(tum_ekipman2)

ortak_modeller=backed_moduller.intersection(cloud_enteg)

ortak_modeller2=backed_moduller&cloud_enteg
print(ortak_modeller2)
print(ortak_modeller)

print("***********************************************")

backed_moduller_sade=backed_moduller.copy()
backed_moduller_sade.intersection_update(cloud_enteg)

print("orjinal:",backed_moduller)
print("sade:",backed_moduller_sade)

print("**************************************************")

hafta_ici={"pazartesi","salı","çaramba","perçembe","cuma"}

hafta_sonu={"cumartesi","pazar"}

print(hafta_ici.isdisjoint(hafta_sonu))

print("**************************************************")

raf_stok={"kalem","defter","silgi","zımba","ajanda"}
iade_listesi={"zımba","ajanda","defter"}

rafta_kalan=raf_stok.difference(iade_listesi)
print(rafta_kalan)

print(raf_stok-iade_listesi)

print("**************************************************")

futbol_kulubu={"ali","zeynep","mert","eda"}
basketbol_kulubu={"eda","ayşe","can","ali"}
tek_kulup=futbol_kulubu.symmetric_difference(basketbol_kulubu)

print(tek_kulup)

print("**************************************************")
kampanyalar={"yaz_indirimi","okul_dönemi","yeni_yıl"}

#kampanyalar.discard("okul_dönemi")
kampanyalar.remove("yaz_indirimi")
print(kampanyalar)
print("**************************************************")
is_kuyruğu={"rapor hazırlama","sunum güncelleme","veri temizleme"}
cekilen_is=is_kuyruğu.pop()
print(cekilen_is)
print(is_kuyruğu)

print("**************************************************")
tum_dersler={"matematik","fizik","programlama","istatislik"}
secilen={"programlama","matematik"}
uygun_mu=secilen.issubset(tum_dersler)
print(uygun_mu)

print("**************************************************")

zorunlu_moduller={"giriş","temel","uygulama"}
ogrenci_plani={"giriş","temel"}
kapsama_durumu=zorunlu_moduller.issuperset(ogrenci_plani)
print(kapsama_durumu)

print("**************************************************")

sabit_cekirdek=frozenset({"python","Django","postegroSQL","redis"})

entegrasyon_katalogu=frozenset({"python","AWS","GCP","redis"})

print(sabit_cekirdek.union(entegrasyon_katalogu))

print("**************************************************")

print(entegrasyon_katalogu.intersection(sabit_cekirdek))


print("**************************************************")

print(entegrasyon_katalogu.difference(sabit_cekirdek))

print(sabit_cekirdek.difference(entegrasyon_katalogu))

print("**************************************************")

print(sabit_cekirdek.symmetric_difference(entegrasyon_katalogu))