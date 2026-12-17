"""
Not ve Başarı Durumu Hesaplama Programı
Vize (%40), final (%60), final barajı (50) ve devamsızlık (maks. 4 hafta)
kurallarına göre öğrenci başarı durumunu hesaplar.
"""


def gecerli_not_al(mesaj):
    """Kullanıcıdan 0-100 arasında geçerli bir ondalıklı not değeri alır."""
    while True:
        ham_girdi = input(mesaj).strip().replace(",", ".")
        if not ham_girdi:
            print("Uyarı: Boş giriş yapılamaz. Lütfen tekrar deneyin.")
            continue
        try:
            not_degeri = float(ham_girdi)
            if 0 <= not_degeri <= 100:
                return not_degeri
            print("Uyarı: Not değeri 0 ile 100 arasında olmalıdır.")
        except ValueError:
            print("Uyarı: Lütfen geçerli bir sayı giriniz (örneğin 75 veya 82.5).")


def devamsizlik_kontrolu():
    """Kullanıcının devamsızlık haftasını alır; 4 haftayı aştıysa True döndürür."""
    while True:
        ham_girdi = input("Devamsız olduğunuz hafta sayısını giriniz: ").strip()
        try:
            devamsizlik = int(ham_girdi)
            if devamsizlik < 0:
                print("Uyarı: Devamsızlık sayısı negatif olamaz.")
                continue
            return devamsizlik > 4
        except ValueError:
            print("Uyarı: Lütfen tam sayı giriniz.")


def harf_notu_hesapla(vize, final, ortalama):
    """Final barajı ve ortalamaya göre harf notu ile durum metnini döndürür."""
    if final < 50:
        return "FF - Final barajı sağlanamadı"
    if ortalama >= 90:
        return "AA"
    if ortalama >= 85:
        return "BA"
    if ortalama >= 80:
        return "BB"
    if ortalama >= 70:
        return "CB"
    if ortalama >= 60:
        return "CC"
    if ortalama >= 50:
        return "DC"
    return "FF"


def ozet_tablo_yazdir(ders_adi, vize, final, ortalama, harf_notu):
    """Hesaplanan ders sonucunu terminalde düzenli bir özet tablo olarak gösterir."""
    print("\n" + "+" + "-" * 48 + "+")
    print(f"| {'DERS SONUÇ ÖZETİ':^46} |")
    print("+" + "-" * 48 + "+")
    print(f"| {'Ders Adı':<18}: {ders_adi:<27} |")
    print(f"| {'Vize (%40)':<18}: {vize:<27} |")
    print(f"| {'Final (%60)':<18}: {final:<27} |")
    print(f"| {'Ortalama':<18}: {ortalama:<27} |")
    print(f"| {'Sonuç / Harf':<18}: {harf_notu:<27} |")
    print("+" + "-" * 48 + "+")


def main():
    """Programın ana akışını ve tekrar hesaplama döngüsünü yönetir."""
    print("=== NOT VE BAŞARI DURUMU HESAPLAMA PROGRAMI ===")

    while True:
        ders_adi = input("\nDers adını giriniz: ").strip() or "İsimsiz Ders"

        if devamsizlik_kontrolu():
            ozet_tablo_yazdir(ders_adi, "-", "-", "-", "DZ (Devamsızlıktan Kaldı)")
        else:
            vize = gecerli_not_al("Vize notunu giriniz: ")
            final = gecerli_not_al("Final notunu giriniz: ")
            ortalama = (vize * 0.40) + (final * 0.60)
            harf_notu = harf_notu_hesapla(vize, final, ortalama)
            ozet_tablo_yazdir(
                ders_adi,
                f"{vize:.2f}",
                f"{final:.2f}",
                f"{ortalama:.2f}",
                harf_notu,
            )

        while True:
            tekrar = input("\nTekrar hesaplama yapmak ister misiniz? (E/H): ").strip().upper()
            if tekrar in ("E", "H"):
                break
            print("Uyarı: Lütfen yalnızca E veya H giriniz.")

        if tekrar == "H":
            print("\nProgram sonlandırıldı. Başarılar!")
            break


if __name__ == "__main__":
    main()
