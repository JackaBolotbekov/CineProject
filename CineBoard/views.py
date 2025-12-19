from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
from .forms import MovieForm # Мы создадим это на следующем шаге
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# 1. Главная страница (Список + Поиск)
def movie_list(request):
    search_query = request.GET.get('q') # Получаем текст из поиска
    if search_query:
        movies = Movie.objects.filter(title__icontains=search_query)
    else:
        movies = Movie.objects.all()
    return render(request, 'movie_list.html', {'movies': movies})

# 2. Добавление фильма
def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form = MovieForm()
    return render(request, 'form.html', {'form': form, 'title': 'Добавить фильм'})

# 3. Регистрация
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('movie_list')
    else:
        form = UserCreationForm()
    return render(request, 'form.html', {'form': form, 'title': 'Регистрация'})

# 4. Удаление (простенькое)
def delete_movie(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    movie.delete()
    return redirect('movie_list')