from django.urls import path
from . import views

app_name = 'word_tools'

urlpatterns = [
    path('to-pdf/', views.to_pdf, name='to_pdf'),
]
