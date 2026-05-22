import re
from pypdf import PdfWriter, PdfReader


def parse_page_numbers(page_str, total_pages):
    """
    '1,3,5' veya '2-4' veya '1,3-5,7' gibi girişleri 0-indexed sayfa listesine çevirir.
    Geçersiz sayfa numaraları hata döndürür.
    """
    pages = set()
    parts = [p.strip() for p in page_str.split(',')]
    for part in parts:
        if '-' in part:
            bounds = part.split('-')
            if len(bounds) != 2:
                raise ValueError(f"Geçersiz aralık: '{part}'")
            start, end = int(bounds[0]), int(bounds[1])
            if start < 1 or end > total_pages or start > end:
                raise ValueError(f"Geçersiz aralık: {start}-{end} (toplam sayfa: {total_pages})")
            pages.update(range(start - 1, end))
        else:
            num = int(part)
            if num < 1 or num > total_pages:
                raise ValueError(f"Geçersiz sayfa numarası: {num} (toplam sayfa: {total_pages})")
            pages.add(num - 1)
    return sorted(pages)


def validate_pdf_file(uploaded_file):
    if uploaded_file.content_type != 'application/pdf':
        raise ValueError("Yalnızca PDF dosyaları kabul edilmektedir.")
    if uploaded_file.size > 50 * 1024 * 1024:
        raise ValueError("Dosya boyutu 50 MB'ı aşamaz.")
    if not uploaded_file.name.lower().endswith('.pdf'):
        raise ValueError("Dosya uzantısı .pdf olmalıdır.")
