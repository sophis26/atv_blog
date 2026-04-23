from django.db import models

# Create your models here.
class Categoria(models.Model): 
    id = models.AutoField(primary_key = True)
    nome = models.CharField(max_length=200)

    def __str__(self): 
        return self.nome

class Post(models.Model):
    id = models.AutoField(primary_key=True)
    titulo= models.CharField(max_length=200)
    conteudo = models.TextField()
    dataPublicacao = models.DateField(auto_now_add=True)
    autor = models.CharField(max_length=200)
    photo = models.ImageField(upload_to= 'posts', blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete = models.PROTECT, related_name='post_categoria')

    def __str__(self):
        return self.titulo
