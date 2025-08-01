from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Quando a URL começar com 'api/', inclua as URLs dos nossos apps
    path('api/', include('users.urls')),
    path('api/', include('blog.urls')),

    # Endpoints de Autenticação JWT para obter e renovar tokens
    # /api/token/ -> para fazer login e pegar o token
    # /api/token/refresh/ -> para renovar um token expirado
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]