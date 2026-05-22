from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('pdf/', include('pdf_tools.urls')),
    path('word/', include('word_tools.urls')),
    path('excel/', include('excel_tools.urls')),
    path('converter/', include('converter.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
