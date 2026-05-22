from django.urls import path
from . import views

app_name = 'pdf_tools'

urlpatterns = [
    path('merge/', views.merge, name='merge'),
    path('delete-pages/', views.delete_pages, name='delete_pages'),
    path('extract-pages/', views.extract_pages, name='extract_pages'),
    path('rotate/', views.rotate, name='rotate'),
    path('add-pages/', views.add_pages, name='add_pages'),
]
