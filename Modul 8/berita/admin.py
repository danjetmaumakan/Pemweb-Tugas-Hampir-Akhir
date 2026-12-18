from django.contrib import admin
from .models import Kategori, Berita, Galeri, Pesan

admin.site.register([Kategori, Berita, Galeri, Pesan])