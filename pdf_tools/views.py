import io
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from pypdf import PdfWriter, PdfReader
from .utils import parse_page_numbers, validate_pdf_file


# ── PDF Birleştir ──────────────────────────────────────────────────────────────

def merge(request):
    if request.method == 'POST':
        files = request.FILES.getlist('pdf_files')
        if len(files) < 2:
            messages.error(request, 'Lütfen en az 2 PDF dosyası seçin.')
            return render(request, 'pdf_tools/merge.html')
        try:
            for f in files:
                validate_pdf_file(f)
            writer = PdfWriter()
            for f in files:
                reader = PdfReader(f)
                for page in reader.pages:
                    writer.add_page(page)
            buffer = io.BytesIO()
            writer.write(buffer)
            buffer.seek(0)
            response = HttpResponse(buffer, content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="merged.pdf"'
            return response
        except ValueError as e:
            messages.error(request, str(e))
        except Exception:
            messages.error(request, 'PDF birleştirme sırasında bir hata oluştu. Dosyalar bozuk olabilir.')
    return render(request, 'pdf_tools/merge.html')


# ── Sayfa Sil ─────────────────────────────────────────────────────────────────

def delete_pages(request):
    if request.method == 'POST':
        pdf_file = request.FILES.get('pdf_file')
        pages_input = request.POST.get('pages', '').strip()
        if not pdf_file:
            messages.error(request, 'Lütfen bir PDF dosyası seçin.')
            return render(request, 'pdf_tools/delete_pages.html')
        try:
            validate_pdf_file(pdf_file)
            reader = PdfReader(pdf_file)
            total = len(reader.pages)
            to_delete = set(parse_page_numbers(pages_input, total))
            if len(to_delete) >= total:
                messages.error(request, 'Tüm sayfaları silemezsiniz.')
                return render(request, 'pdf_tools/delete_pages.html')
            writer = PdfWriter()
            for i, page in enumerate(reader.pages):
                if i not in to_delete:
                    writer.add_page(page)
            buffer = io.BytesIO()
            writer.write(buffer)
            buffer.seek(0)
            response = HttpResponse(buffer, content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="deleted_pages.pdf"'
            return response
        except ValueError as e:
            messages.error(request, str(e))
        except Exception:
            messages.error(request, 'İşlem sırasında bir hata oluştu.')
    return render(request, 'pdf_tools/delete_pages.html')


# ── Sayfa Çıkar ───────────────────────────────────────────────────────────────

def extract_pages(request):
    if request.method == 'POST':
        pdf_file = request.FILES.get('pdf_file')
        pages_input = request.POST.get('pages', '').strip()
        if not pdf_file:
            messages.error(request, 'Lütfen bir PDF dosyası seçin.')
            return render(request, 'pdf_tools/extract_pages.html')
        try:
            validate_pdf_file(pdf_file)
            reader = PdfReader(pdf_file)
            total = len(reader.pages)
            to_extract = parse_page_numbers(pages_input, total)
            writer = PdfWriter()
            for i in to_extract:
                writer.add_page(reader.pages[i])
            buffer = io.BytesIO()
            writer.write(buffer)
            buffer.seek(0)
            response = HttpResponse(buffer, content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="extracted_pages.pdf"'
            return response
        except ValueError as e:
            messages.error(request, str(e))
        except Exception:
            messages.error(request, 'İşlem sırasında bir hata oluştu.')
    return render(request, 'pdf_tools/extract_pages.html')


# ── PDF Döndür ────────────────────────────────────────────────────────────────

def rotate(request):
    if request.method == 'POST':
        pdf_file = request.FILES.get('pdf_file')
        angle = request.POST.get('angle', '90')
        pages_input = request.POST.get('pages', '').strip()
        if not pdf_file:
            messages.error(request, 'Lütfen bir PDF dosyası seçin.')
            return render(request, 'pdf_tools/rotate.html')
        try:
            angle = int(angle)
            if angle not in (90, 180, 270):
                raise ValueError('Geçersiz döndürme açısı.')
            validate_pdf_file(pdf_file)
            reader = PdfReader(pdf_file)
            total = len(reader.pages)
            if pages_input:
                to_rotate = set(parse_page_numbers(pages_input, total))
            else:
                to_rotate = set(range(total))
            writer = PdfWriter()
            for i, page in enumerate(reader.pages):
                if i in to_rotate:
                    page.rotate(angle)
                writer.add_page(page)
            buffer = io.BytesIO()
            writer.write(buffer)
            buffer.seek(0)
            response = HttpResponse(buffer, content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="rotated.pdf"'
            return response
        except ValueError as e:
            messages.error(request, str(e))
        except Exception:
            messages.error(request, 'İşlem sırasında bir hata oluştu.')
    return render(request, 'pdf_tools/rotate.html')


# ── Sayfa Ekle ────────────────────────────────────────────────────────────────

def add_pages(request):
    if request.method == 'POST':
        base_file = request.FILES.get('base_pdf')
        insert_file = request.FILES.get('insert_pdf')
        position = request.POST.get('position', '').strip()
        if not base_file or not insert_file:
            messages.error(request, 'Lütfen iki PDF dosyası da seçin.')
            return render(request, 'pdf_tools/add_pages.html')
        try:
            validate_pdf_file(base_file)
            validate_pdf_file(insert_file)
            base_reader = PdfReader(base_file)
            insert_reader = PdfReader(insert_file)
            total = len(base_reader.pages)
            insert_at = total  # varsayılan: sona ekle
            if position:
                pos = int(position)
                if pos < 1 or pos > total + 1:
                    raise ValueError(f'Geçersiz konum: {pos} (1 ile {total+1} arasında olmalı)')
                insert_at = pos - 1
            writer = PdfWriter()
            for i, page in enumerate(base_reader.pages):
                if i == insert_at:
                    for p in insert_reader.pages:
                        writer.add_page(p)
                writer.add_page(page)
            if insert_at == total:
                for p in insert_reader.pages:
                    writer.add_page(p)
            buffer = io.BytesIO()
            writer.write(buffer)
            buffer.seek(0)
            response = HttpResponse(buffer, content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="added_pages.pdf"'
            return response
        except ValueError as e:
            messages.error(request, str(e))
        except Exception:
            messages.error(request, 'İşlem sırasında bir hata oluştu.')
    return render(request, 'pdf_tools/add_pages.html')
