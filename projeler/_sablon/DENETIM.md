# Denetim Kaydı (`DENETIM.md`)

Her önemli teslimden ve GitHub'a yüklemeden (`git push`) önce bu 3 kontrol tamamlanır.

## 1. Kalite (QA)
- [ ] İstenen tüm özellikler eksiksiz çalışıyor.
- [ ] Metin ve tasarımda klasik yapay zekâ klişeleri temizlendi.
- [ ] `README.md` anlaşılır ve güncel.

## 2. Güvenlik (GitHub Push Öncesi Zorunlu)
- [ ] `.env`, API anahtarı, şifre veya kişisel veri kodda/commit'te yok.
- [ ] `.gitignore` aktif ve hassas dosyalar hariç tutuldu.
- [ ] Bağımlılık ve yapılandırma ayarları kontrol edildi.

## 3. Hukuk & Uyum Ön İnceleme
- [ ] Kullanılan açık kaynak kütüphanelerin ve görsellerin lisans/telif durumu uygun.
- [ ] Kişisel veri toplanıyorsa KVKK/GDPR ve gizlilik metni gereksinimi not edildi.
- [ ] Proje lisansı (`LICENSE`) belirlendi.
