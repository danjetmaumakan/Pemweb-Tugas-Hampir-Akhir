from django import forms
from .models import Berita, Galeri

class BeritaForm(forms.ModelForm):
    class Meta:
        model = Berita
        fields = ['judul', 'kategori', 'isi', 'gambar']

    def clean_judul(self):
        judul = self.cleaned_data['judul']
        if len(judul) < 5:
            raise forms.ValidationError('Judul minimal 5 karakter.')
        return judul
    from .models import Galeri

class GaleriForm(forms.ModelForm):
    class Meta:
        model = Galeri
        fields = ['judul', 'gambar']

from .models import Pesan

class PesanForm(forms.ModelForm):
    class Meta:
        model = Pesan
        fields = ['nama', 'email', 'isi']