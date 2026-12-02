# AI Ofisi

C-level şirket hiyerarşisi (CEO, COO, CTO, CDO, CMO, CISO, CLO, CFO), ayrılmış bölüm denetimleri, Toplantı Odası ve yerel 2D piksel sanal ofis paneliyle çalışan kişisel AI çalışma alanı.

## Yapı
- `ofisplan.md` — Organizasyon şeması, toplantı protokolü, kota ve güvenlik planı
- `AGENTS.md` — Tüm projelerde geçerli ortak kurallar, kırmızı çizgiler ve onay sınırları
- `.agents/skills/` — Uzman departman skill'leri:
  - `ofis-standartlari` (COO / çekirdek standartlar & compact hafıza)
  - `toplanti-ve-ceo` (Toplantı Odası + CEO nihai denetim kapısı)
  - `sosyal-medya-cmo` (CMO + kanal kuralları + 8/10 tutma denetimi)
  - `tasarim-cdo` (CDO + klişesiz tasarım & görsel denetim)
  - `guvenlik-ciso` (CISO + yetkili güvenlik & GitHub `push` denetimi)
  - `hukuk-clo` (CLO + KVKK, telif, lisans & reklam etiketi ön incelemesi)
- `panel/` — Yerel 2D piksel sanal ofis ve canlı proje/denetim paneli (`panel/ofisi-ac.bat` veya `python panel/baslat.py`, yalnız `127.0.0.1`)
- `projeler/_sablon/` — Her yeni proje için hazır `PLAN.md`, `DURUM.md`, `KARARLAR.md`, `DENETIM.md`, `TOPLANTI.md` şablonları (`projeler/*` ayrı GitHub depoları için `.gitignore` ile izoledir)
