from django.urls import path
from .views import UserRegistrationView

urlpatterns = [
    # Mapeia a URL /register/ para a view de registro
    path('register/', UserRegistrationView.as_view(), name='user-registration'),
]