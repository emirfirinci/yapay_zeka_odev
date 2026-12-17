# Yapay Zekâ Çıktılarının Karşılaştırılması ve Doğrulanması

Bu dosyada; ilk (ham) promptlar ile iyileştirilmiş (detaylı) promptların çıktıları arasındaki farklar, aynı promptun **Google Gemini** ve **OpenAI ChatGPT** araçlarındaki karşılaştırması ve üretilen kodların doğruluk kontrolleri yer almaktadır.

---

## 1. İlk Prompt vs. İyileştirilmiş Prompt Karşılaştırması

| Kriter | İlk (Ham) Prompt Çıktısı | İyileştirilmiş Prompt Çıktısı |
| :--- | :--- | :--- |
| **Kod Yapısı** | Tüm kodlar tek bir blok hâlinde, fonksiyonlara bölünmeden yazıldı. | `gecerli_not_al`, `devamsizlik_kontrolu`, `harf_notu_hesapla` ve `main` olmak üzere modüler fonksiyonlar kullanıldı. |
| **Hata Yönetimi (Validation)** | Sadece basit bir `float(input())` kullanıldı; metin girildiğinde program `ValueError` verip çöktü. | `try-except` ve `while` döngüleri ile metin girişi, boş değer, virgül/nokta farkı, negatif devamsızlık ve 0–100 dışı sayılar engellendi. |
| **Algoritma ve Kurallar** | Harf notu aralıkları ve final barajı belirsiz/genel bırakıldı. | Final barajı (< 50), devamsızlık sınırı (> 4 hafta) ve kesin harf notu aralıkları eksiksiz uygulandı. |
| **Okunabilirlik & Çıktı** | Yorum satırı yok denecek kadar az, çıktı düz metin şeklindeydi. | Her fonksiyona docstring eklendi, terminal çıktısı düzenli bir genel not özeti tablosu olarak biçimlendirildi. |

---

## 2. Aynı Promptun İki Farklı Araçta Karşılaştırılması (Gemini vs. ChatGPT)

**Test Edilen Prompt:** `promptlar.md` dosyasındaki **Prompt 5 (İyileştirilmiş)**

| Karşılaştırma Kriteri | Google Gemini | OpenAI ChatGPT (Gerçek Çıktı) |
| :--- | :--- | :--- |
| **Kod Organizasyonu** | İstenen tüm fonksiyon isimlerine birebir sadık kalarak temiz bir `main()` yapısı kurdu. | İstenen tüm fonksiyonları eksiksiz oluşturdu ve `sonuclar` listesiyle tüm dersleri en sonda toplu tablo olarak yazdırdı. |
| **Girdi Doğrulama (Validation)** | `try-except ValueError` ve 0–100 kontrolü ile güvenli giriş sağladı. | Ekstra olarak boş girişi engelledi, `.replace(",", ".")` ile virgüllü not girişini kabul etti ve negatif devamsızlığı reddetti. |
| **Döngü ve Akış Kontrolü** | Tekrar hesaplama sorusunda (`E/H`) kısa ve sade bir kontrol kullandı. | Geçersiz `E/H` girişlerinde kullanıcıyı `while` döngüsüyle tekrar uyardı; ancak `if tekrar == "H": break` kontrolü iki kez tekrarlanmış. |
| **Çıktı ve Tablo Biçimi** | Her ders hesaplamasının hemen ardından özet tablo gösterdi. | Ders adına göre hizalanmış (`<18`, `<10` vb.) geniş bir **GENEL NOT ÖZETİ** tablosu oluşturdu. |

---

## 3. Doğruluk Kontrolü ve Test Senaryoları

Üretilen nihai Python kodu (`ciktilar/not_hesaplayici.py`), aşağıdaki senaryolarla test edilmiş ve doğrulanmıştır:

| Test Senaryosu | Girilen Değerler | Beklenen Sonuç | Program Çıktısı | Durum |
| :--- | :--- | :--- | :--- | :--- |
| **Normal Geçme** | Vize: 70, Final: 80, Devamsızlık: 2 | Ort: 76.00, CB (Geçti) | Ort: 76.00, CB (GEÇTİ) | Başarılı |
| **Virgüllü Not Girişi** | Vize: `75,5`, Final: `80,5` | Ort: 78.50, CB | Ort: 78.50, CB | Başarılı |
| **Final Barajı Altı** | Vize: 100, Final: 40, Devamsızlık: 0 | Ort: 64.00, FF (Final barajı) | FF - Final barajı sağlanamadı | Başarılı |
| **Devamsızlıktan Kalma** | Vize: 90, Final: 95, Devamsızlık: 5 | DZ (Devamsızlıktan Kaldı) | DZ (Not istenmeden direkt eklendi) | Başarılı |
| **Hatalı Metin / Boş Giriş** | Vize: `"abc"` veya boş Enter | Uyarı verip tekrar sorması | Hata mesajı + tekrar isteme | Başarılı |
| **Sınır Dışı Değer** | Final: `120` veya Devamsızlık: `-2` | Aralık/negatif uyarısı | Uyarı mesajı + tekrar isteme | Başarılı |
