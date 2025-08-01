from rest_framework import generics
from rest_framework.permissions import AllowAny # Importe esta permissão
from django.contrib.auth.models import User
from .serializers import UserRegistrationSerializer

class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    # AQUI DIZEMOS QUE ESTA VIEW ESPECÍFICA NÃO PRECISA DE AUTENTICAÇÃO
    # Isso permite que novos usuários se registrem.
    permission_classes = [AllowAny]