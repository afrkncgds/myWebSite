# CV İçerik Rehberi (ATS uyumlu sürüm)

Bu dosya ATS'ye uygun CV'nin içeriğini, nasıl kullanılacağını ve ilana göre nasıl uyarlanacağını anlatır. CV metni [build_ats.py](build_ats.py) içindeki `TR` ve `EN` sözlüklerinde. Değiştirdikten sonra şu komutla yeniden üret:

```bash
python3 cv/build_ats.py
```

`.docx` dosyalarının da üretilmesi için bir kez `pip3 install python-docx` gerekir.

## Dosyalar ve ne zaman hangisi

| Dosya | Ne zaman |
| --- | --- |
| `public/files/ayhan_furkan_cagdas_cv_ats.pdf` | Kariyer.net, LinkedIn Easy Apply, şirket kariyer portalları (TR ilanlar) |
| `public/files/ayhan_furkan_cagdas_cv_ats.docx` | Portal "Word yükleyin" diyorsa veya PDF'i yanlış okuyorsa |
| `public/files/ayhan_furkan_cagdas_cv_ats_en.pdf` / `.docx` | İngilizce ilanlar, yurt dışı ve uzaktan çalışma başvuruları |
| `public/files/ayhan_furkan_cagdas_cv.pdf` (fotoğraflı, iki kolonlu) | E-postayla bir kişiye doğrudan gönderirken, görüşmeye çıktı götürürken |

Kural: insana giden CV tasarımlı olan, sisteme yüklenen CV ATS sürümü.

## ATS için uygulanan kurallar

1. **Tek kolon, yukarıdan aşağı okuma sırası.** İki kolonlu CV'lerde ATS sol ve sağ kolonu karıştırabiliyor. Yeni CV'de her şey tek akışta.
2. **Standart bölüm başlıkları.** Profesyonel Özet, İş Deneyimi, Projeler, Teknik Beceriler, Eğitim, Sertifikalar, Diller. ATS'ler bu isimleri tanıyor. "Neler yaptım" gibi yaratıcı başlıklar kullanılmadı.
3. **Gerçek metin, ikon ve fotoğraf yok.** İletişim bilgileri ikonla değil düz yazıyla. Fotoğraf ATS tarafından okunmuyor, bazı sistemlerde ayrıştırmayı bozuyor.
4. **Harf aralığı (letter-spacing) yok.** Başlıklarda harf aralığı olunca PDF'ten metin "P R O F E S Y O N E L" diye çıkıyordu. Kaldırıldı ve metin çıkarımı test edildi.
5. **Tutarlı tarih biçimi.** Her satırda `2023 – Günümüz` gibi `YIL – YIL`.
6. **Unvan + şirket + şehir ayrı satırlarda.** ATS'nin "iş unvanı" ve "şirket" alanlarını doğru doldurması için.
7. **Anahtar kelimeler hem ayrı listede hem madde içinde.** "React" kelimesi hem Temel Yetkinlikler'de hem iş deneyimi maddelerinde geçiyor. ATS'ler bağlam içindeki kelimeye daha çok puan veriyor.
8. **Standart font (Arial), linkler tıklanabilir.**

## Başlık (headline) seçenekleri

İlandaki unvana göre CV'nin en üstündeki satırı değiştir (`headline` alanı). ATS ilk olarak bu satırı ilan unvanıyla eşleştiriyor.

- Genel: `Full-Stack Developer | Senior Frontend Developer | Takım Lideri`
- Frontend ilanı: `Senior Frontend Developer | React & TypeScript`
- Full-stack ilanı: `Full-Stack Developer | React, Node.js`
- Liderlik ilanı: `Frontend Team Lead | Senior Frontend Developer`
- Mobil ilanı: `React Native Developer | Frontend Developer`

## Anahtar kelime bankası

İlanda geçen ve sende gerçekten olan kelimeleri Temel Yetkinlikler listesinin başına al. Sende olmayan bir kelimeyi ekleme; görüşmede sorulur.

- **Frontend:** React, React.js, TypeScript, JavaScript, ES6+, HTML5, CSS3, Sass, SCSS, Svelte, Responsive Design, Pixel Perfect, Bootstrap, jQuery, Vite
- **Backend:** Node.js, Express, REST API, API entegrasyonu, C#, .NET, ASP.NET MVC, Entity Framework, ADO.NET
- **Veri:** SQL, MySQL, MongoDB
- **Mobil:** React Native, Android
- **Web/Pazarlama:** WordPress, SEO, Teknik SEO, Data Layer, Web Performansı, Core Web Vitals (sadece ilanda geçerse ve yaptıysan)
- **Süreç:** Takım Liderliği, Proje Yönetimi, Mentorluk, Müşteri İletişimi, Agile / Scrum (sadece kullandıysan)
- **İngilizce eşdeğerleri:** Team Leadership, Mentoring, Stakeholder Communication, Cross-functional Collaboration

Not: ATS'ler kısaltma ile açık adı her zaman eşleştirmiyor. Bu yüzden "JS" değil "JavaScript", "TS" değil "TypeScript" yazıldı.

## İlana göre uyarlama (5 dakikalık kontrol)

1. İlandaki unvanı `headline` satırına yaz (yukarıdaki seçeneklerden).
2. İlandaki ilk 5–8 teknik kelimeyi işaretle. Sende olanları Temel Yetkinlikler'in başına taşı.
3. En uygun iki maddeyi Pine-up deneyiminin en üstüne al.
4. Profesyonel Özet'in ilk cümlesinde ilanın ana teknolojisi geçsin.
5. `python3 cv/build_ats.py` ile yeniden üret, PDF'i aç, 2 sayfayı geçmediğini kontrol et.

## Kopyala-yapıştır metinleri

Kariyer.net ve LinkedIn formlarında "Hakkımda / Özet" alanı için:

> React, TypeScript, React Native ve Node.js ile uçtan uca web ve mobil uygulama geliştiren Full-Stack Developer. Pine-up Reklam Ajansı'nda Senior Frontend Developer ve takım lideri olarak projeleri ekibe dağıtıyor, yazılım tarafının tamamından sorumluyum. VitrA, Honda ve Bitay gibi markalar için responsive, performans ve SEO odaklı projeler geliştirdim. Yazılımdan önce 11 yıl perakendede çalıştım ve mağaza müdürlüğü yaptım; ekip yönetimi ve müşteri iletişimi deneyimimi yazılım ekiplerine taşıyorum.

İngilizce:

> Full-Stack Developer building web and mobile applications end to end with React, TypeScript, React Native and Node.js. As Senior Frontend Developer and team lead at Pine-up Advertising Agency, I distribute projects across the team and own the software side. Delivered responsive, performance- and SEO-focused projects for brands such as VitrA, Honda and Bitay. Before software I spent 11 years in retail, including as a store manager, and bring that team management and client communication experience to development teams.

LinkedIn başlığı (220 karakter sınırı):

> Full-Stack Developer | Senior Frontend Developer & Team Lead @ Pine-up | React · TypeScript · React Native · Node.js · WordPress · SEO

Yetenekler alanı (virgülle):

> React, TypeScript, JavaScript, React Native, Node.js, Express, REST API, WordPress, SEO, HTML5, CSS3, Sass, Svelte, C#, .NET, SQL, MongoDB, Git, Takım Liderliği, Proje Yönetimi

## Senin doldurman gereken boşluklar

Bu bilgiler bende yoktu, uydurmadım. Eklersen CV belirgin şekilde güçlenir:

- **Rakamlar.** ATS ve İK en çok ölçülebilir sonuçlara bakıyor. Örnekler: kaç kişilik ekibi yönettiğin (Pine-up), yılda kaç proje teslim edildiği, bir sitede sayfa hızı veya SEO skorunun ne kadar arttığı, mağazada yönettiğin personel sayısı ve ciro hedefi.
- **Perakende firma adları.** "Perakende Sektörü" yerine gerçek firma adları ve son unvan daha güvenilir duruyor.
- **İngilizce seviyesi.** Bir sınav ya da kurs seviyesi varsa (ör. B1) yaz. İlanlar sıklıkla seviye filtreliyor.
- **Arapça seviyesi.**
- **İÜ'deki yeni bölüm.** 9 Aralık sonrası Eğitim kısmını yeni bölüm ve "Devam ediyor" ile güncelle.
- **Yayındaki projeler.** React Native uygulamalarından biri mağazaya çıkarsa linkini Projeler'e ekle.

## Yapılmaması gerekenler

- CV'yi tablo, metin kutusu veya iki kolonlu bir şablona taşıma.
- Becerileri yıldız, çubuk veya yüzde ile gösterme. ATS bunları okumuyor, İK da güvenmiyor.
- PDF'i "Yazdır → görüntü olarak" kaydetme; metin seçilebilir kalmalı.
- Dosya adını `cv_son_son2.pdf` gibi bırakma. `ayhan_furkan_cagdas_cv_ats.pdf` doğru format.
