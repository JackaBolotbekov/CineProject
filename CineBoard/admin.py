from django.contrib import admin
from .models import Genre, Rating, Tag, Movie

admin.site.register(Genre)
admin.site.register(Rating)
admin.site.register(Tag)
admin.site.register(Movie)