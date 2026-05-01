from django.urls import path
from . import views

urlpatterns = [
    path('kirish/', views.kirish, name='kirish'),
    path('royxat/', views.royxatdan_otish, name='royxat'),
    path('chiqish/', views.chiqish, name='chiqish'),
]