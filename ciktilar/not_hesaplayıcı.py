
def gecerli_not_al(mesaj):
    """Kullanıcıdan 0-100 arasında geçerli bir not alır."""
    while True:
        try:
            not_degeri = input(mesaj).strip()

            if not_degeri == "":
                print("Hata: Boş giriş yapamazsınız.")
                continue

            not_degeri = float(not_degeri.replace(",", "."))

            if 0 <= not_degeri <= 100:
                return not_degeri
            else:
                print("Hata: Not 0 ile 100 arasında olmalıdır.")

        except ValueError:
            print("Hata: Lütfen geçerli bir sayısal değer giriniz.")


def devamsizlik_kontrolu():
    """Devamsızlık haftasını kontrol eder ve sonucu döndürür."""
    while True:
        try:
            devamsizlik = int(input("Devamsız olduğunuz hafta sayısını giriniz: "))

            if devamsizlik < 0:
                print("Hata: Devamsızlık negatif olamaz.")
                continue

            if devamsizlik > 4:
                print("Sonuç: DZ (Devamsızlıktan Kaldı)")
                return True

            return False

        except ValueError:
            print("Hata: Lütfen tam sayı giriniz.")


def harf_notu_hesapla(vize, final, ortalama):
    """Ortalama ve final barajına göre harf notunu belirler."""

    if final < 50:
        return "FF - Final barajı sağlanamadı"

    if ortalama >= 90:
        return "AA"
    elif ortalama >= 85:
        return "BA"
    elif ortalama >= 80:
        return "BB"
    elif ortalama >= 70:
        return "CB"
    elif ortalama >= 60:
        return "CC"
    elif ortalama >= 50:
        return "DC"
    else:
        return "FF"


def main():
    """Not hesaplama programını çalıştırır."""

    print("=" * 55)
    print("       NOT VE BAŞARI DURUMU HESAPLAMA PROGRAMI")
    print("=" * 55)

    sonuclar = []

    while True:
        ders_adi = input("\nDers adını giriniz: ").strip()

        if ders_adi == "":
            ders_adi = "İsimsiz Ders"

        print("\n--- Devamsızlık Kontrolü ---")

        devamsiz_mi = devamsizlik_kontrolu()

        if devamsiz_mi:
            sonuclar.append([
                ders_adi, "-", "-", "-", "DZ"
            ])

        else:
            print("\n--- Not Girişi ---")

            vize = gecerli_not_al("Vize notunu giriniz: ")
            final = gecerli_not_al("Final notunu giriniz: ")

            ortalama = (vize * 0.40) + (final * 0.60)

            harf_notu = harf_notu_hesapla(
                vize, final, ortalama
            )

            if harf_notu.startswith("FF"):
                durum = "KALDI"
            else:
                durum = "GEÇTİ"

            sonuclar.append([
                ders_adi,
                f"{vize:.2f}",
                f"{final:.2f}",
                f"{ortalama:.2f}",
                harf_notu
            ])

            print("\nDers hesaplaması tamamlandı.")
            print(f"Başarı durumu: {durum}")

        tekrar = input(
            "\nTekrar hesaplama yapmak ister misiniz? (E/H): "
        ).strip().upper()

        if tekrar == "H":
            break

        while tekrar != "E":
            print("Lütfen E veya H giriniz.")
            tekrar = input(
                "Tekrar hesaplama yapmak ister misiniz? (E/H): "
            ).strip().upper()

            if tekrar == "H":
                break

        if tekrar == "H":
            break

    # Sonuç tablosunu ekrana yazdırma
    print("\n" + "=" * 75)
    print("                    GENEL NOT ÖZETİ")
    print("=" * 75)

    print(
        f"{'DERS':<18}"
        f"{'VİZE':<10}"
        f"{'FİNAL':<10}"
        f"{'ORTALAMA':<12}"
        f"{'HARF NOTU':<25}"
    )

    print("-" * 75)

    for sonuc in sonuclar:
        print(
            f"{sonuc[0]:<18}"
            f"{sonuc[1]:<10}"
            f"{sonuc[2]:<10}"
            f"{sonuc[3]:<12}"
            f"{sonuc[4]:<25}"
        )

    print("=" * 75)
    print("Program tamamlandı. İyi günler!")


if __name__ == "__main__":
    main()
