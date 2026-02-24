from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Post
from .forms import AutorForm, CategoriaForm, PostForm, BusquedaForm


def inicio(request):
    posts = Post.objects.all()[:10]
    return render(request, "blog/inicio.html", {"posts": posts})


def crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Autor creado exitosamente.")
            return redirect("crear_autor")
    else:
        form = AutorForm()
    return render(request, "blog/crear_autor.html", {"form": form})


def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría creada exitosamente.")
            return redirect("crear_categoria")
    else:
        form = CategoriaForm()
    return render(request, "blog/crear_categoria.html", {"form": form})


def crear_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Post creado exitosamente.")
            return redirect("inicio")
    else:
        form = PostForm()
    return render(request, "blog/crear_post.html", {"form": form})


def buscar(request):
    form = BusquedaForm()
    resultados = None

    if request.GET.get("query"):
        form = BusquedaForm(request.GET)
        if form.is_valid():
            query = form.cleaned_data["query"]
            resultados = Post.objects.filter(titulo__icontains=query)

    return render(request, "blog/buscar.html", {"form": form, "resultados": resultados})
