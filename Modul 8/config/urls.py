from django.contrib.auth.views import LogoutView
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from berita import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('berita/', views.daftar, name='daftar'),
    path('berita/<slug:slug>/', views.detail, name='detail'),
    path('tambah/', views.simpan, name='tambah'),
    path('berita/<slug:slug>/ubah/', views.simpan, name='ubah'),
    path('berita/<slug:slug>/hapus/', views.hapus, name='hapus'),
    path('cari/', views.cari, name='cari'),
    path('galeri/', views.galeri, name='galeri'),
    path('galeri/<int:pk>/hapus/', views.hapus_foto, name='hapus_foto'),
    path('kontak/', views.kontak, name='kontak'),
    path('register/', views.register, name='register'),
    path('login/', views.Masuk.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
