from django.db import models

# Справочник жанров
class Genre(models.Model):
    name = models.CharField(max_length=100, verbose_name="Жанр")
    def __str__(self): return self.name

# Справочник рейтингов (заполняем через админку по ТЗ)
class Rating(models.Model):
    value = models.CharField(max_length=10, verbose_name="Оценка (звезды)")
    def __str__(self): return self.value

# Справочник тегов (заполняем через админку по ТЗ)
class Tag(models.Model):
    name = models.CharField(max_length=50, verbose_name="Тег")
    def __str__(self): return self.name

# Сам фильм
class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, verbose_name="Жанр")
    release_date = models.DateField(verbose_name="Дата выхода")
    # Связь с рейтингом и тегами
    rating = models.ForeignKey(Rating, on_delete=models.SET_NULL, null=True, verbose_name="Рейтинг")
    tags = models.ManyToManyField(Tag, verbose_name="Теги")

    def __str__(self): return self.title