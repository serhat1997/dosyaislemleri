import os
import subprocess
import tempfile
import shutil
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from django.conf import settings


ALLOWED_EXCEL_EXTENSIONS = {'.xlsx', '.xls'}


def _validate_excel_file(uploaded_file):
    ext = os.path.splitext(uploaded_file.name)[1].lower()
    if ext not in ALLOWED_EXCEL_EXTENSIONS:
        raise ValueError(f"Desteklenmeyen dosya türü. İzin verilenler: .xlsx, .xls")
    if uploaded_file.size > 50 * 1024 * 1024:
        raise ValueError("Dosya boyutu 50 MB'ı aşamaz.")


def to_pdf(request):
    if request.method == 'POST':
        uploaded = request.FILES.get('excel_file')
        if not uploaded:
            messages.error(request, 'Lütfen bir Excel dosyası seçin.')
            return render(request, 'excel_tools/to_pdf.html')
        try:
            _validate_excel_file(uploaded)
            libreoffice = getattr(settings, 'LIBREOFFICE_PATH', 'soffice')
            tmp_dir = tempfile.mkdtemp()
            try:
                input_path = os.path.join(tmp_dir, uploaded.name)
                with open(input_path, 'wb') as f:
                    for chunk in uploaded.chunks():
                        f.write(chunk)
                cmd = [libreoffice, '--headless', '--convert-to', 'pdf', '--outdir', tmp_dir, input_path]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                if result.returncode != 0:
                    raise RuntimeError('LibreOffice dönüştürme hatası. LibreOffice kurulu mu?')
                base_name = os.path.splitext(uploaded.name)[0]
                pdf_path = os.path.join(tmp_dir, base_name + '.pdf')
                if not os.path.exists(pdf_path):
                    raise RuntimeError('PDF dosyası oluşturulamadı.')
                with open(pdf_path, 'rb') as f:
                    response = HttpResponse(f.read(), content_type='application/pdf')
                response['Content-Disposition'] = f'attachment; filename="{base_name}.pdf"'
                return response
            finally:
                shutil.rmtree(tmp_dir, ignore_errors=True)
        except ValueError as e:
            messages.error(request, str(e))
        except RuntimeError as e:
            messages.error(request, str(e))
        except subprocess.TimeoutExpired:
            messages.error(request, 'Dönüştürme zaman aşımına uğradı.')
        except Exception:
            messages.error(request, 'Beklenmeyen bir hata oluştu.')
    return render(request, 'excel_tools/to_pdf.html')
