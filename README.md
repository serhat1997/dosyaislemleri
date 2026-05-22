# DocuConvert - Belge Dönüştürücü

Python/Django ile geliştirilmiş profesyonel belge dönüştürme web uygulaması.

## Özellikler

### PDF İşlemleri
- **PDF Birleştir** — Birden fazla PDF'i tek dosyada birleştir
- **Sayfa Sil** — PDF'den belirli sayfaları kaldır
- **Sayfa Çıkar** — PDF'den belirli sayfaları ayrı dosya olarak al
- **PDF Döndür** — Sayfaları 90°/180°/270° döndür
- **Sayfa Ekle** — Bir PDF'e başka PDF sayfaları ekle

### Dönüştürme (LibreOffice gerektirir)
- **Word → PDF** — DOCX / DOC dosyalarını PDF'e dönüştür
- **Excel → PDF** — XLSX / XLS dosyalarını PDF'e dönüştür

## Kurulum

```bash
# Bağımlılıkları yükle
pip install -r requirements.txt

# Veritabanını oluştur
python manage.py migrate

# Statik dosyaları topla (production)
python manage.py collectstatic

# Geliştirme sunucusunu başlat
python manage.py runserver
```

## LibreOffice Kurulumu (Word/Excel → PDF için)

1. [LibreOffice](https://www.libreoffice.org/download/libreoffice/) indirin ve kurun
2. `document_converter/settings.py` dosyasında `LIBREOFFICE_PATH` ayarını kontrol edin:
   ```python
   LIBREOFFICE_PATH = r'C:\Program Files\LibreOffice\program\soffice.exe'
   ```

## Proje Yapısı

```
document_converter/    # Django proje ayarları
core/                  # Ana uygulama (ana sayfa)
pdf_tools/             # PDF işlemleri
word_tools/            # Word dönüştürme
excel_tools/           # Excel dönüştürme
converter/             # Genel dönüştürücü
templates/             # HTML şablonları
static/                # CSS, JS dosyaları
media/                 # Geçici dosyalar
```

## Güvenlik

- Yalnızca izin verilen dosya türleri kabul edilir
- Maksimum dosya boyutu: 50 MB
- Geçici dosyalar işlem sonrasında silinir
- CSRF koruması aktif

## Geliştirme Ortamı

- Python 3.10+
- Django 6.x
- Bootstrap 5.3
