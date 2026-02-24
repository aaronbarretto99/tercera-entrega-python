from django.db import models


class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    email = models.EmailField()

    class Meta:
        verbose_name_plural = "Autores"

    def __str__(self):
        return self.nombre


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categorias"

    def __str__(self):
        return self.nombre


class Post(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name="posts")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name="posts")
    fecha_publicacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha_publicacion"]

    def __str__(self):
        return self.titulo
