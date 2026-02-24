from django import forms
from .models import Autor, Categoria, Post


class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ["nombre", "bio", "email"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre del autor"}),
            "bio": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Biografía"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "correo@ejemplo.com"}),
        }


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre de la categoría"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Descripción"}),
        }


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["titulo", "contenido", "autor", "categoria"]
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control", "placeholder": "Título del post"}),
            "contenido": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Contenido del post"}),
            "autor": forms.Select(attrs={"class": "form-select"}),
            "categoria": forms.Select(attrs={"class": "form-select"}),
        }


class BusquedaForm(forms.Form):
    query = forms.CharField(
        max_length=200,
        label="Buscar posts",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Escribí lo que querés buscar..."}),
    )
