from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.home),
    path('contact/', views.contact),
    path('form/', views.form, name='form'),
]
