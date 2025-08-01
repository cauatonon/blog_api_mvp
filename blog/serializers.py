from rest_framework import serializers
from .models import Post
from django.contrib.auth.models import User

# Serializer para mostrar informações básicas do autor, sem expor dados sensíveis.
class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name']


class PostSerializer(serializers.ModelSerializer):
    # Usamos o AuthorSerializer para mostrar os dados do autor de forma aninhada
    author = AuthorSerializer(read_only=True)
    
    class Meta:
        model = Post
        # Listamos os campos que queremos que apareçam no JSON
        fields = ['id', 'title', 'content', 'author', 'created_at']