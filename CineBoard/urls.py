from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('add/', views.add_movie, name='add_movie'),
    path('register/', views.register, name='register'),
    path('login/', LoginView.as_view(template_name='form.html'), name='login'), # Готовый вход от Django
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'), # Готовый выход
    path('delete/<int:pk>/', views.delete_movie, name='delete_movie'),
]