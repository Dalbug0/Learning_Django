from django.contrib import admin
from .models import Movie, Pet, Bookstore

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'release_year', 'genre', 'duration')
    search_fields = ('title', 'director')
    list_filter = ('genre', 'release_year')

@admin.register(Pet)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'breed', 'birth_date', 'owner_name')
    search_fields = ('name', 'breed')


@admin.register(Bookstore)
class BookstoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'opening_year', 'books_available', 'website')
    search_fields = ('name', 'location')
