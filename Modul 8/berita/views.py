from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from .forms import PesanForm
from django.db.models import Q
from .models import Galeri
from .forms import GaleriForm
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .forms import BeritaForm
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Berita, Kategori

def home(request):
    return render(request, 'home.html', {
        'terbaru': Berita.objects.all()[:3],
        'foto': Galeri.objects.all()[:4]})

def about(request):
    return render(request, 'about.html')

def daftar(request):
    data = Berita.objects.all()
    aktif = request.GET.get('kategori', '')
    if aktif.isdigit():
        data = data.filter(kategori_id=aktif)
    page = Paginator(data, 6).get_page(request.GET.get('page'))
    return render(request, 'daftar.html', {
        'page': page, 'aktif': aktif,
        'kategori': Kategori.objects.all()})

def detail(request, slug):
    b = get_object_or_404(Berita, slug=slug)
    return render(request, 'detail.html', {'b': b})

@login_required
def simpan(request, slug=None):
    obj = get_object_or_404(Berita, slug=slug) if slug else None
    if obj and not (request.user.is_staff or request.user == obj.penulis):
        raise PermissionDenied
    form = BeritaForm(request.POST or None, request.FILES or None, instance=obj)
    if form.is_valid():
        b = form.save(commit=False)
        if not obj:
            b.penulis = request.user
        b.save()
        messages.success(request, 'Berita berhasil disimpan.')
        return redirect('detail', b.slug)
    return render(request, 'form.html', {'form': form})

@login_required
def hapus(request, slug):
    b = get_object_or_404(Berita, slug=slug)
    if not (request.user.is_staff or request.user == b.penulis):
        raise PermissionDenied
    if request.method == 'POST':
        b.delete()
        messages.success(request, 'Berita berhasil dihapus.')
        return redirect('daftar')
    return render(request, 'hapus.html', {'b': b})

def cari(request):
    q = request.GET.get('q', '').strip()
    data = Berita.objects.none()
    if q:
        data = Berita.objects.filter(
            Q(judul__icontains=q) | Q(isi__icontains=q) |
            Q(kategori__nama__icontains=q))
    page = Paginator(data, 6).get_page(request.GET.get('page'))
    return render(request, 'cari.html', {'q': q, 'page': page})

def galeri(request):
    form = GaleriForm(request.POST or None, request.FILES or None)
    if request.method == 'POST':
        if not request.user.is_authenticated:
            raise PermissionDenied
        if form.is_valid():
            form.instance.pengunggah = request.user
            form.save()
            messages.success(request, 'Foto berhasil ditambahkan.')
            return redirect('galeri')
    page = Paginator(Galeri.objects.all(), 8).get_page(request.GET.get('page'))
    return render(request, 'galeri.html', {'form': form, 'page': page})

@login_required
def hapus_foto(request, pk):
    g = get_object_or_404(Galeri, pk=pk)
    if not (request.user.is_staff or request.user == g.pengunggah):
        raise PermissionDenied
    if request.method == 'POST':
        g.delete()
        messages.success(request, 'Foto berhasil dihapus.')
    return redirect('galeri')

def kontak(request):
    form = PesanForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Pesan berhasil dikirim.')
        return redirect('kontak')
    return render(request, 'kontak.html', {'form': form})

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        messages.success(request, 'Akun berhasil dibuat.')
        return redirect('home')
    return render(request, 'akun.html', {'form': form, 'judul': 'Daftar Akun'})

class Masuk(LoginView):
    template_name = 'akun.html'
    extra_context = {'judul': 'Login'}

    def form_invalid(self, form):
        messages.error(self.request, 'Login gagal.')
        return super().form_invalid(form)