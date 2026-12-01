import time


def menu_goster(baslik="ÖĞRENCİ YÖNETİM SİSTEMİ"):
    print("\n---", baslik, "---")
    print("1. Öğrenci Ekleme")
    print("2. Öğrenci Silme")
    print("3. Tüm Öğrencileri Listeleme")
    print("4. Key Değerine Göre Listeleme")
    print("5. Çıkış")


def ogrenci_ekle(ogrenci_listesi):
    ad = input("Öğrencinin adı: ")
    soyad = input("Öğrencinin soyadı: ")
    vize = int(input("Vize notu: "))
    final = int(input("Final notu: "))

    ogrenci = {
        "ad": ad,
        "soyad": soyad,
        "vize": vize,
        "final": final
    }

    ogrenci_listesi.append(ogrenci)
    print(ad, soyad, "sisteme eklendi.")


def ogrenci_sil(ogrenci_listesi):
    if len(ogrenci_listesi) == 0:
        print("Sistemde kayıtlı öğrenci yok.")
        return

    silinecek_ad = input("Silmek istediğiniz öğrencinin adı: ")

    for ogrenci in ogrenci_listesi:
        if ogrenci["ad"].lower() == silinecek_ad.lower():
            ogrenci_listesi.remove(ogrenci)
            print(ogrenci["ad"], ogrenci["soyad"], "kaydı silindi.")
            return

    print("Bu isimle eşleşen öğrenci bulunamadı.")


def ogrencileri_listele(ogrenci_listesi, bekleme=0.5):
    if len(ogrenci_listesi) == 0:
        print("Sistemde kayıtlı öğrenci yok.")
        return

    print("\n--- Kayıtlı Öğrenciler ---")
    for ogrenci in ogrenci_listesi:
        print("Ad:", ogrenci["ad"])
        time.sleep(bekleme)
        print("Soyad:", ogrenci["soyad"])
        time.sleep(bekleme)
        print("Vize:", ogrenci["vize"])
        time.sleep(bekleme)
        print("Final:", ogrenci["final"])
        print("--------------------")
        time.sleep(bekleme)


def key_ile_listele(ogrenci_listesi, bekleme=0.5):
    if len(ogrenci_listesi) == 0:
        print("Sistemde kayıtlı öğrenci yok.")
        return

    anahtar = input("Görüntülemek istediğiniz bilgi (ad, soyad, vize, final): ").lower()

    if anahtar in ogrenci_listesi[0]:
        print("\n---", anahtar, "Bilgileri ---")
        for ogrenci in ogrenci_listesi:
            print(ogrenci["ad"], "->", anahtar + ":", ogrenci[anahtar])
            time.sleep(bekleme)
    else:
        print("Hata: Girdiğiniz key değeri bulunamadı!")


def programi_calistir():
    ogrenciler = []

    while True:
        menu_goster()
        secim = input("Seçiminiz (1-5): ")

        if not secim.isdigit():
            print("Hata: Lütfen sayısal bir değer giriniz!")
            continue

        secim = int(secim)

        if secim == 1:
            ogrenci_ekle(ogrenciler)
        elif secim == 2:
            ogrenci_sil(ogrenciler)
        elif secim == 3:
            ogrencileri_listele(ogrenciler)
        elif secim == 4:
            key_ile_listele(ogrenciler)
        elif secim == 5:
            print("Çıkış yapılıyor...")
            break
        else:
            print("Hata: Lütfen 1 ile 5 arasında bir sayı giriniz!")


programi_calistir()
