# AI Ofisi — Master Plan (`ofisplan.md`)

Bu belge, C-level şirket hiyerarşisiyle çalışan kişisel ve profesyonel **AI Ofisi** sisteminin ana planıdır.

---

## 1. Organizasyon Şeması (C-Level Kadro & Ayrılmış Denetim)

| Ünvan | Departman | Sorumluluk | İlgili Skill |
|---|---|---|---|
| **CEO** | Yönetim & Nihai Denetim | Strateji, departmanlar arası bütünlük, **son denetim ve onay kapısı** | `toplanti-ve-ceo` |
| **COO** | Operasyon & Hafıza | Proje planı (`PLAN.md`), compact hafıza (`DURUM.md`), süreç takibi | `ofis-standartlari` |
| **CTO** | Teknoloji & Yazılım | Yazılım mimarisi, kodlama, Git/GitHub yapısı, teknik fizibilite | `ofis-standartlari` |
| **CDO** | Tasarım & Marka | Klişesiz UI/UX, portföy ve web tasarımı, tasarım denetimi | `tasarim-cdo` |
| **CMO** | Pazarlama & Sosyal Medya | Reels, Hikaye, UGC, WP duyuru, kulüp kitleri, **8/10 tutma denetimi** | `sosyal-medya-cmo` |
| **CISO** | Güvenlik & Sızma Testi | Yetkili projelerde kod/secret/`push` güvenliği ve zafiyet denetimi | `guvenlik-ciso` |
| **CLO** | Hukuk & Uyum | KVKK/GDPR, telif, lisans, reklam etiketi ve sözleşme ön incelemesi | `hukuk-clo` |
| **CFO** | Finans & Kota | Token/kota verimliliği, model seçimi, reklam/proje bütçe takibi | `ofis-standartlari` |

---

## 2. Toplantı Odası (Departmanlar Arası Senkronizasyon)

Ekipler birbirinden kopuk çalışmaz; kritik noktalarda **Toplantı Odası** açılır ve sonuç `TOPLANTI.md` dosyasına kaydedilir:
- **CMO + CTO:** Pazarlama, ürünün gerçekte nasıl çalıştığını ve teknik sınırlarını anlayıp doğru vaatle içerik üretir.
- **CLO + CTO / CISO:** Hukuk ve güvenlik, yazılımla KVKK, çerez, veri saklama ve lisans kurallarını kod yazılmadan netleştirir.
- **CDO + CMO:** Görsel dil, web sitesi estetiği ve sosyal medya kreatifleri tek marka gibi konuşur.
- **CEO Kapanışı:** Tüm bölüm denetimleri bittikten sonra son kontrolü CEO yapar ve kullanıcı onayına sunar.

---

## 3. Klasör ve GitHub İzolasyon Mimarisi

```text
ai-ofisi/                                ← GitHub: sude-culgatay/ai-ofis (SADECE ofis sistemi)
├── ofisplan.md                          ← Bu dosya
├── AGENTS.md                            ← Ortak anayasa
├── panel/                               ← 2D Piksel Sanal Ofis + Canlı Proje/Denetim Paneli
│   ├── baslat.py                        ← Yerel sunucu (yalnız 127.0.0.1)
│   └── index.html                       ← 2D piksel ofis sahnesi + kontrol paneli
├── .agents/skills/
│   ├── ofis-standartlari/SKILL.md       ← COO + Çekirdek standartlar & compact
│   ├── toplanti-ve-ceo/SKILL.md         ← Toplantı odası + CEO son denetim
│   ├── sosyal-medya-cmo/SKILL.md        ← CMO + Kanal kuralları + 8/10 denetim
│   ├── tasarim-cdo/SKILL.md             ← CDO + Klişesiz tasarım + tasarım denetimi
│   ├── guvenlik-ciso/SKILL.md           ← CISO + Güvenlik & push denetimi
│   └── hukuk-clo/SKILL.md               ← CLO + KVKK/Telif/Lisans ön denetimi
└── projeler/
    ├── _sablon/                         ← Yeni proje şablonu (GitHub'da görünür)
    └── <proje-adi>/                     ← (.gitignore ile izole — her proje KENDİ GitHub reposuna gider!)
```

---

## 4. Tıkanmayı Önleme, Kota ve Güvenlik Kuralları
- **Boşta 0 token:** Ajanlar yalnızca tetiklendiğinde çalışır.
- **Compact hafıza:** Her oturum sonunda `DURUM.md` en fazla 15–20 satırla güncellenir; sohbet ağırlaşmadan `/compact` kullanılır.
- **Hibrit model (CFO disiplini):** Rutin/yönlendirme/özet ekonomik modelde; tasarım, mimari, son metin, güvenlik ve hukuk denetimi güçlü modelde çalışır.
- **İnsan onayı:** Yayınlama, mail, `git push`, silme ve ödeme işlemleri asla kullanıcı onayı olmadan yapılmaz.
