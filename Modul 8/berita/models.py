from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Kategori(models.Model):
    nama = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nama

class Berita(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    isi = models.TextField()
    gambar = models.ImageField(upload_to='berita/', blank=True)
    kategori = models.ForeignKey(Kategori, on_delete=models.PROTECT)
    penulis = models.ForeignKey(User, on_delete=models.CASCADE)
    dibuat = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-dibuat']

    def save(self, *args, **kwargs):
        if not self.slug:
            dasar = slugify(self.judul) or 'berita'
            slug, n = dasar, 2
            while Berita.objects.filter(slug=slug).exists():
                slug, n = f'{dasar}-{n}', n + 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.judul

class Galeri(models.Model):
    judul = models.CharField(max_length=100)
    gambar = models.ImageField(upload_to='galeri/')
    pengunggah = models.ForeignKey(User, on_delete=models.CASCADE)
    dibuat = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-dibuat']

    def __str__(self):
        return self.judul

class Pesan(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField()
    isi = models.TextField()
    dikirim = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama