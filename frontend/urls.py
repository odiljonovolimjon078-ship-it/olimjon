from django.urls import path
from frontend import views
 
urlpatterns = [
    path('', views.mahsulotlar_view, name='home'),
    path('nav/', views.nav, name='nav'),
    path('mahsulotlar/', views.mahsulotlar_view, name='mahsulotlar'),
    path('savat/', views.savat, name='savat'),
    path('savatga/<int:mahsulot_id>/', views.savatga_qoshish, name='savatga_qoshish'),
    path('savatdan-ochir/<int:item_id>/', views.savatdan_ochirish, name='savatdan_ochirish'),
    path('mahsulot/<int:pk>/', views.mahsulot_detail, name='mahsulot_detail'),
    path('mahsulot/<int:pk>/savat/', views.savatga_qosh, name='savatga_qosh'),
    path('api/qidiruv/', views.qidiruv_api, name='qidiruv_api'),  # ← yangi
]
 