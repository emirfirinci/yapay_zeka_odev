# Sonuç ve Kişisel Değerlendirme

## 1. Çalışma Sürecinde Karşılaşılan Sorunlar
* İlk (ham) promptlar kullanıldığında yapay zekâ araçları hata yakalama (`try-except`), final barajı ve devamsızlık gibi kritik kenar durumlarını (edge cases) kendiliğinden eklemedi.
* İlk denemelerde farklı bir sohbet bağlamı açık kaldığında yapay zekâ alakasız bir konu üzerinden yanıt üretebildi; bu nedenle yeni ve temiz bir sohbet başlatarak doğru bağlamı kurmak gerekti.
* ChatGPT çıktısında `E/H` döngüsünde `if tekrar == "H": break` satırı gereksiz yere iki kez yer almıştı; kod okunabilirliği açısından bu tür küçük tekrarların insan gözüyle kontrol edilmesi gerektiği görüldü.

## 2. Yapay Zekânın Avantajları
* **Hız ve Üretkenlik:** Temel algoritma iskeleti ve girdi doğrulama blokları dakikalar içinde oluşturuldu.
* **Yaratıcı Çözümler:** İstenmemiş olmasına rağmen virgül-nokta dönüşümü (`.replace(",", ".")`) ve toplu özet tablosu gibi kullanıcı deneyimini iyileştiren detaylar eklendi.
* **Öğrenme Desteği:** Fonksiyonlara ayrılmış ve docstring eklenmiş kodlar sayesinde modüler programlama mantığı daha net kavrandı.

## 3. Yapay Zekânın Sınırlılıkları
* **Prompt Bağımlılığı:** İstekler net, kurallı ve aşamalı ifade edilmediğinde çıktılar yüzeysel veya eksik kalmaktadır.
* **Doğrulama İhtiyacı:** Üretilen kodların doğrudan kopyalanıp kullanılması risklidir; sınır değerlerle (50 puan, 4 hafta devamsızlık, negatif sayılar) mutlaka test edilmelidir.
* **Bağlam Sapması:** Eski sohbet geçmişi yeni görevlerde yanıt kalitesini ve doğruluğunu bozabilir.

## 4. Genel Değerlendirme
Bu çalışma sonucunda üretken yapay zekâ araçlarının doğru prompt mühendisliği ile birleştiğinde çok güçlü bir programlama asistanı olduğu görülmüştür. Ancak nihai ürünün doğruluğu, güvenliği ve kod kalitesi her zaman geliştiricinin eleştirel kontrolüne bağlıdır.
