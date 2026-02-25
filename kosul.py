oturum_acik=True
hesap_durumu="Aktif"

plan=" Pro "

ulke=" TR "
kategori="video"

dosya_boyutu_gb=8
kota_kalan_gb=15
plan=plan.strip().lower()
ulke=ulke.strip().lower()
kategori=kategori.strip().lower()
uygun_ulkeler=("tr","de","us")
yasakli_kategoriler=("zararlı","yasaklı")
if not oturum_acik:
    print("lütfen oturum açınız")
elif hesap_durumu !="Aktif":
    print("hesabınız aktif değil")
elif ulke not in uygun_ulkeler:
    print("ülkeye hizmet verilmiyor")
elif kategori in yasakli_kategoriler:
    print("rededildi yasaklı kategori içinde")
elif plan not in ("ücretsiz","pro","kurumsal"):
    print("planınız uygun değildir")
else:
    if plan=="ücretsiz" and dosya_boyutu_gb<=1 and kota_kalan_gb>=dosya_boyutu_gb:
        print("dosya yüklendi: ücretsi plan 1gb içinde")
    elif plan=="pro" and dosya_boyutu_gb<=10 and kota_kalan_gb>=dosya_boyutu_gb:
        print("dosya yüklendi: pro plan 1ogb içinde")
    elif plan=="kurumsal" and dosya_boyutu_gb<=50 and kota_kalan_gb>=dosya_boyutu_gb:
        print("dosya yüklendi: kurumsal plan: 50gb içinde")
    else:
        if plan=="ücretsiz" and dosya_boyutu_gb>=1:
            print("red: ücretsiz planda max 1gb dosya yükleyebilirsiniz")
        elif plan=="pro" and dosya_boyutu_gb>=10:
            print("red: pro planda max 10gb dosya yükleyebilirsiniz")
        elif plan=="kurumsal"and dosya_boyutu_gb>=50:
            print("red: kurumsal planda max 50gb dosya yükleyebilirsiniz")
        elif kota_kalan_gb<dosya_boyutu_gb:
            print("kota yetersiz.Alan boşaltın veya plan yükseltin")
        else:
            print("bilinmeyen nedenden ötürü hata")


            
            

      
        





"""ulke="TR"
ilce="Menteşe"
urun_kategori="Elektronik"
agirlik=12
yasakli_bolgeler=("Askeri Bölgeler","Gümrüksüz Alanlar")
yasakli_kategoriler=("Yanıcı","patlayıcı")
uygun_ulkeler=("TR","KKTC")
agirlik_limiti=30
if ulke in uygun_ulkeler:
    if ilce not in yasakli_bolgeler:
        if urun_kategori not in yasakli_kategoriler:
            if agirlik<=agirlik_limiti:
                print("kargo uygun:kargonuz sevkiyata çıktı")
            else:
                print("ağırlık limiti aşıldı! ağırlık max 30kg olmalıdır")
        else:
            print("ürün kategorisi uygun değildir")
    else:
        print("sevk bölgesi kısıtlı")
print("ülkeye sevkiyat yapılmıyor")






devamsizlik=8
devamsizlik_limiti=10
disiplin_ihlali=False
not_ortalamasi=72

if devamsizlik<=devamsizlik_limiti:
    if not disiplin_ihlali:
        if not_ortalamasi>=90:
            print("AA ile geçti")
        else:
            if not_ortalamasi>=80:
                print("BA ile geçti")
            else:
                if not_ortalamasi>=70:
                    print("BB ile geçti.")

                else:
                    if not_ortalamasi>=60:
                        print("CB ile geçti.")
                    else:
                        print("Başarısız.")
    else:
        print("disiplinsizlikten başarısız")
else:
    print("devamsızlıktan başarısız.")
                
        


oturum_acik=True
urun_stokta=True
teslimat="Expres"
fiyat=1450

if not oturum_acik:
    print("oturumunuz kapalı,giriş yapınız")

else:
    if urun_stokta:
        if teslimat in ("Expres","standart"):
            if fiyat>=2000:
                print("sipariş onaylandı.kargo ücretsizdir(Yüksek tutar)")
            else:
                if 1000<=fiyat<2000:
                    print("sipariş onaylandı. indirimli kargo")
                else:
                    print("siparariş onaylandı. standart kargo")
        else:
            print("geçersiiz teslimat türü")
    else:
        print("ürün stokta mevcut değil")


kimlik_dogrulandi=True

yasakli=False
rol="Admin"

sayfa="yönetim"

if kimlik_dogrulandi:
    if not yasakli:
        if rol=="Admin" or rol=="Editör":
            if sayfa=="yönetim":
                print("Yönetim sayafasında işlem yapabilirsiniz")
            else:
                print("sadece görüntüleyebilirsiniz")
        
        else:
            print("sayafda değişiklik yapacak yetkiniz yok maalesef")
    else:
        print("hesabın yasaklı")
else:
    print("giriş başarısız tekrar deneyeniz")"""

