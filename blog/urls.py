from django.urls import path
from .views import PostListCreateView

urlpatterns = [
    # Mapeia a URL /posts/ para a view que lista e cria posts
    path('posts/', PostListCreateView.as_view(), name='post-list-create'),
]