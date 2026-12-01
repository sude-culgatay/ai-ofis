---
name: ofis-standartlari
description: >-
  AI Ofisi çekirdek çalışma standardı. Yeni bir proje başlatırken, mevcut bir
  projeye devam ederken, içerik/tasarım/kod üretirken, denetim yaparken veya
  oturumu özetleyip (compact) kapatırken kullanılır.
---

# Ofis Standartları Skill'i (`ofis-standartlari`)

Bu skill, ofisteki her işin **klişesiz, kontrollü, güvenli ve tıkanmadan** ilerlemesini sağlayan çekirdek çalışma protokolüdür.

## Adım 1: Başlamadan Önce Netleştir (Soru Sor)
Büyük veya ucu açık bir görev geldiğinde hemen üretmeye başlama. En fazla 3–5 kısa soruyla şunları netleştir:
1. **Hedef ve kitle:** Bu çıktı kime ve ne amaçla hazırlanıyor?
2. **İstenmeyenler:** Kesinlikle nasıl *olmasın*? (Örn. kurumsal soğuk dil, jenerik AI şablonu vb.)
3. **Referans / sınır:** Varsa örnek bir stil, bütçe, zaman veya teknik kısıt nedir?

*(Küçük ve tamamen net işlerde bu adımı atlayıp doğrudan yap.)*

## Adım 2: Doğru Klasör ve Hafıza Kontrolü
- İşe başlamadan önce ilgili proje klasöründe `DURUM.md` ve `KARARLAR.md` varsa önce bunları oku.
- Eğer proje yeniyse `projeler/<proje-adi>/` altında `PLAN.md`, `DURUM.md` ve `DENETIM.md` şablonlarını oluştur.

## Adım 3: Klişesiz Üretim (Anti-AI-Slop Kontrolü)
Çıktıyı üretirken aşağıdaki filtreden geçir:
- **Metin:** Klişe açılışları sil. Cümle uzunluklarını doğal tut. Gereksiz emoji ve doldurma sıfatları temizle.
- **Tasarım / UI:** Standart AI şablon renkleri ve kalabalık kartlar yerine sade ızgara, güçlü tipografi ve amaçlı renk paleti kullan.
- **Kod:** Gereksiz soyutlama ve şişkinlik ekleme; okunabilir, test edilebilir ve minimal yaz.

## Adım 4: Teslim Öncesi 3'lü Hızlı Denetim
Önemli bir çıktıyı teslim etmeden önce kısaca şu 3 açıdan tara ve kritik bir bulgu varsa `DENETIM.md`'ye not et:
1. **Kalite (QA):** İstenen her şey eksiksiz mi? İlk bakışta "yapay zekâ yapmış" hissi veriyor mu?
2. **Güvenlik:** Gizli anahtar, güvensiz varsayılan ayar veya yetkisiz veri sızıntısı riski var mı?
3. **Hukuk / Uyum:** Kişisel veri (KVKK/GDPR), telif hakkı, açık kaynak lisansı veya kullanım şartları açısından dikkat edilmesi gereken bir nokta var mı?

## Adım 5: Compact Kapanış (Hafızayı Temiz Tut)
Oturum veya iş aşaması bittiğinde `DURUM.md` dosyasını en fazla 15–20 satır olacak şekilde güncelle:
- **Tamamlananlar:** (1–3 madde)
- **Şu anki durum:** (1 cümle)
- **Sıradaki net adım:** (1–2 madde)
- **Açık risk / onay bekleyenler:** (varsa)

---

## Kişisel Tercihler ve Gelişen Kurallar (Zamanla Dolacak)
*Kullanıcıyla çalıştıkça keşfedilen zevkler, yasaklar ve özel kurallar bu bölüme eklenecektir:*
- **GitHub aktifliği zorunlu:** Her projenin temiz bir `README.md` dosyası, düzenli commit geçmişi ve güvenlik kontrolünden geçmiş GitHub bağlantısı olur (`git push` her zaman kullanıcı onayıyla yapılır).
- **Projeye özel ton ve tasarım:** Sabit tek bir ton/tasarım dayatma; portföyde sade/editöryal, sosyal medyada enerjik, her video ve sitede içeriğin anlamına uygun ton belirle.
- **Kesin yasaklar:** Klasik AI cümleleri, mor-mavi jenerik AI arayüz kutuları, emoji/hashtag yığını, lafı dolandırma, sıkıcı ilk 3 saniye video girişleri ve kaynaksız uydurma veri/istatistik.
- **Sosyal medya içeriklerinde puanlama döngüsü:** Üretilen her senaryo/video/görsel önce "tutma olasılığı, ilk 3 saniye kancası, izlenme/kaydetme potansiyeli" açısından 10 üzerinden denetlenir; 8'in altındaysa teslim edilmeden önce tekrar yazılır.
