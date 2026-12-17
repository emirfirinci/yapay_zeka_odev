# Prompt Tasarımı ve İyileştirme Süreci

Bu dosyada, Python tabanlı **Not ve Başarı Durumu Hesaplama Programı** geliştirme sürecinde kullanılan 5 farklı ilk (ham) prompt ve bu promptların daha etkili, detaylı hâle getirilmiş iyileştirilmiş versiyonları yer almaktadır.

---

## Prompt 1: Genel Program İskeleti ve Not Hesaplama

**İlk (Ham) Prompt:**
> Python'da öğrencinin vize ve final notunu alıp ortalamasını hesaplayan bir kod yaz.

**İyileştirilmiş Prompt:**
> Sen deneyimli bir Python geliştiricisisin. Üniversite öğrencileri için konsol tabanlı bir not hesaplama programı yazmanı istiyorum. Kullanıcıdan vize (%40) ve final (%60) notlarını `float` olarak al, ağırlıklı ortalamayı hesapla ve ekrana 2 ondalık basamakla yazdır. Kodun başına kısa bir açıklama ekle ve temel Python yapıları dışında harici bir kütüphane kullanma.

---

## Prompt 2: Harf Notu ve Geçme/Kalma Mantığı (Algoritma)

**İlk (Ham) Prompt:**
> Ortalamaya göre harf notu veren ve geçip kaldığını söyleyen if else yaz.

**İyileştirilmiş Prompt:**
> Yukarıdaki not hesaplama programına harf notu ve geçme/kalma mantığı ekle. Kurallar şu şekilde olsun:
> - 90–100: AA
> - 85–89: BA
> - 80–84: BB
> - 70–79: CB
> - 60–69: CC
> - 50–59: DC
> - 0–49: FF (Kaldı)
> Ayrıca öğrencinin geçebilmesi için ağırlıklı ortalamanın en az 50 olması ve final notunun en az 50 olması zorunludur. Final 50'nin altındaysa ortalama 50'den yüksek olsa bile "FF - Final barajı sağlanamadı" şeklinde çıktı ver. Bu mantığı `harf_notu_hesapla(vize, final, ortalama)` adlı ayrı bir fonksiyon olarak yaz.

---

## Prompt 3: Devamsızlık Kontrolü Ekleme

**İlk (Ham) Prompt:**
> Programa devamsızlık ekle, çok devamsızlığı varsa kalsın.

**İyileştirilmiş Prompt:**
> Programa dönemlik ders devamsızlık kontrolü ekle. Kullanıcıdan toplam hafta sayısını (varsayılan 14 hafta) veya doğrudan devamsız olduğu ders sayısını (tam sayı) iste. Eğer devamsızlık hakkı olan 4 haftayı (veya %30 sınırını) aştıysa, vize ve final notlarına hiç bakmadan veya hesaplama sonunda "DZ (Devamsızlıktan Kaldı)" sonucunu göster. Kodun okunabilir olması için bu kontrolü `devamsizlik_kontrolu()` şeklinde bir fonksiyon hâline getir.

---

## Prompt 4: Hata Yakalama ve Girdi Doğrulama (Input Validation)

**İlk (Ham) Prompt:**
> Kullanıcı yanlış bir şey girerse program çökmesin.

**İyileştirilmiş Prompt:**
> Python not hesaplama programını hatalı kullanıcı girişlerine karşı dayanıklı hâle getir. Kullanıcı not yerine metin (örneğin "abc"), boş değer veya 0–100 aralığı dışında (örneğin -10 veya 150) bir sayı girdiğinde program çökmesin; `try-except` ve `while` döngüleri kullanarak anlaşılır bir uyarı mesajı versin ve geçerli değer girilene kadar tekrar sorsun. Bu işlem için tekrar kullanılabilir `gecerli_not_al(mesaj)` fonksiyonu oluştur.

---

## Prompt 5: Kodun Temizlenmesi, Menü ve Dokümantasyon

**İlk (Ham) Prompt:**
> Bu kodları birleştirip düzgün çalışır hâle getir.

**İyileştirilmiş Prompt:**
> Tüm fonksiyonları (`gecerli_not_al`, `devamsizlik_kontrolu`, `harf_notu_hesapla`) tek bir temiz Python dosyasında (`not_hesaplayici.py`) birleştir. Kullanıcıya birden fazla ders için arka arkaya hesaplama yapabilmesi adına "Tekrar hesaplama yapmak ister misiniz? (E/H)" seçeneği sunan bir ana döngü (`main()` fonksiyonu ve `if __name__ == "__main__":` bloğu) ekle. Her fonksiyonun ne yaptığını açıklayan kısa docstring yorumları yaz ve çıktıları terminalde düzenli bir özet tablosu şeklinde göster.
