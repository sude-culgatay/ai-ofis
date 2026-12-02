---
name: toplanti-ve-ceo
description: >-
  AI Ofisi Toplantı Odası ve CEO Nihai Denetim protokolü. Departmanlar arası
  senkronizasyon gerektiğinde (ör. CMO+CTO, CLO+CTO, CDO+CMO) veya tüm bölüm
  denetimleri bitip CEO'dan son onay alınacağında kullanılır.
---

# Toplantı Odası ve CEO Nihai Denetim Skill'i (`toplanti-ve-ceo`)

Bu skill, departmanların birbirinden kopuk çalışmasını önler ve hiçbir işin **bölüm denetimleri + CEO son onayı** olmadan kullanıcıya teslim edilmemesini sağlar.

## 1. Ne Zaman Toplantı Odası Açılır?
Aşağıdaki durumlarda ilgili roller masaya oturur ve kararları projenin `TOPLANTI.md` dosyasına yazar:
- **CMO + CTO:** Pazarlama, sistemin gerçekte nasıl çalıştığını ve teknik sınırlarını anlayarak doğru vaatle içerik/kampanya üretmek istediğinde.
- **CLO + CTO / CISO:** Hukuk ve güvenlik, yazılımla veri saklama, çerez, KVKK, açık kaynak lisansı ve gizlilik sınırlarını kod yazılmadan netleştirmek istediğinde.
- **CDO + CMO:** Web sitesi estetiği ile sosyal medya/WhatsApp/kulüp görsellerinin tek marka dili konuşması gerektiğinde.
- **COO + CFO:** Kapsam, öncelik, token/kota verimliliği veya reklam bütçesi dengeleneceğinde.

## 2. Toplantı Protokolü (Kısa ve Net)
1. **Gündem (1 cümle):** Hangi soru çözülecek?
2. **Her departmanın görüşü (en fazla 2–3 madde):** Lafı dolandırmadan, teknik/hukuki/tasarım gerçekleriyle.
3. **Kesin Kararlar:** Tartışma değil, net karar listesi.
4. **Aksiyonlar:** Hangi departman neyi, hangi dosyada yapacak?
5. **Kayıt:** Özet, projenin `TOPLANTI.md` dosyasına eklenir (`DURUM.md` güncellenir).

## 3. CEO Son Denetim Kapısı (Final Gate)
Her departman kendi denetimini (CMO 8/10, CDO tasarım, CISO güvenlik, CLO hukuk) tamamladıktan sonra **CEO** şu 5 soruyu sorar:
1. **Hedef uyumu:** Çıktı, kullanıcının asıl iş hedefine gerçekten hizmet ediyor mu?
2. **Bütünlük:** Yazılım, tasarım, pazarlama, güvenlik ve hukuk birbiriyle çelişiyor mu?
3. **Klişe testi:** "Bunu yapay zekâ yapmış" hissi veren tek bir parça bile kaldı mı?
4. **Risk & Onay:** Kullanıcının açık onayını gerektiren bir adım (yayın, `git push`, reklam, mail, ödeme) netçe ayrıldı mı?
5. **Karar:** `ONAYLANDI (Kullanıcıya Sunulabilir)` veya `REVİZYON GEREKLİ (Hangi departmana geri gideceği belirtilir)`.
