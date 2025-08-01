from rest_framework import generics
from .models import Post
from .serializers import PostSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

# generics.ListCreateAPIView já vem com a lógica pronta para Listar (GET) e Criar (POST)
class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all().order_by('-created_at') # Pega todos os posts, ordenados pelo mais recente
    serializer_class = PostSerializer
    # AQUI DIZEMOS QUE QUALQUER UM PODE LER (GET), MAS SÓ AUTENTICADOS PODEM ESCREVER (POST)
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # Quando um novo post for criado, este método é chamado
        # Ele associa o post ao usuário que fez a requisição (o usuário logado)
        serializer.save(author=self.request.user)