from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    # related_name permite que, a partir de um usuário, acessemos seus posts com user.posts.all()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    created_at = models.DateTimeField(auto_now_add=True) # Salva a data de criação automaticamente
    updated_at = models.DateTimeField(auto_now=True)     # Salva a data da última atualização

    def __str__(self):
        return self.title