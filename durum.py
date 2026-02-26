"""komut_parcalari=["git","push","match","catch"]

match komut_parcalari:
    case ["git","commit"]:
        islem="yeni repo başlatılıyor"
    case ["git","commit","-m",mesaj]:
        islem=f"commit oluşturuluyor: {mesaj}"
    
    case ["git","push",hedef]:
        islem=f"{hedef}-> hedefine gönderiliyor.."
    case ["git",alt_komut,*diger]:
        islem=f"git komutu: {alt_komut}, ek argümanlar: {diger}"
    
    case _:
        islem="tanımlanmayan komut"
    

print(islem)
        


nokta=(3,5)

match nokta:

    case (0,0):
        konum="orjin"
    
    case (0,y):
        konum=f"Y ekseni üzerinde Y->{y}"
    
    case (x,0):
        konum=f"X ekseni üzerinde X->{x}"
    case (x,y):
        konum=f"düzlemde herhangi bir yer ({x},{y})"

print(konum)
    



yas=12

match yas:
    case _ if yas <0:
        kategori="geçersiz"
    case _ if yas<=6:
        kategori="çocuk ücretsiz"
    case _ if yas<18:
        kategori="öğrenci bileti"
    case _ if yas<=65:
        kategori="tam bilet"

    case _ :
        kategori="indirimli bilet"


print(f"Yaş: {yas}->kategori:{kategori}")"""

