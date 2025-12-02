from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views import View
from .models import Movie, Pet, Bookstore
from .forms import MovieForm, BookstoreForm

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('movie_list')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('movie_list')
        else:
            return render(request, 'login.html', {'error': 'Неверные данные!'})
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form = MovieForm()
    return render(request, 'add_movie.html', {'form': form})

# Функциональное представление — HTML
def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    return render(request, 'movie_detail.html', {'movie': movie})

# Функциональное представление — JSON
def movie_json(request, id):
    movie = get_object_or_404(Movie, id=id) 
    data = {
    'title': movie.title,
    'director': movie.director, 
    'release_year': movie.release_year, 
    'genre': movie.genre,
    'duration': movie.duration,
    }
    return JsonResponse(data)
 
# Классовое представление — JSON
class MovieJsonView(View):
    def get(self, request, id):
        movie = get_object_or_404(Movie, id=id)
        return JsonResponse({
    'title': movie.title,
    'director': movie.director, 
    'release_year': movie.release_year, 
    'genre': movie.genre,
    'duration': movie.duration,
})

def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'movie_list.html', {'movies': movies})




# Функциональное представление — HTML
def Pet_detail(request, id):
    pet = get_object_or_404(Pet, id=id)
    return render(request, 'Pet_detail.html', {'pet': pet})

# Функциональное представление — JSON
def Pet_json(request, id):
    pet = get_object_or_404(Pet, id=id) 
    data = {
    'name': pet.name,
    'species': pet.species, 
    'birth_date': str(pet.birth_date),
    'breed': pet.breed,
    'owner_name': pet.owner_name,
    'age_years': pet.age_years,
    'age_months': pet.age_months,
    }
    return JsonResponse(data)
 
# Классовое представление — JSON
class PetJsonView(View):
    def get(self, request, id):
        pet = get_object_or_404(Pet, id=id)
        return JsonResponse({
    'name': pet.name,
    'species': pet.species, 
    'birth_date': str(pet.birth_date), 
    'breed': pet.breed,
    'owner_name': pet.owner_name,
    'age_years': pet.age_years,
    'age_months': pet.age_months,
})




@login_required
def Bookstore_detail(request, id):
    bookstore = get_object_or_404(Bookstore, id=id)
    return render(request, 'Bookstore_detail.html', {'Bookstore': bookstore})

@login_required
def Bookstore_json(request, id):
    bookstore = get_object_or_404(Bookstore, id=id) 
    data = {
    'name': bookstore.name,
    'location': bookstore.location, 
    'opening_year': str(bookstore.opening_year),
    'books_available': bookstore.books_available,
    'website': bookstore.website,
    }
    return JsonResponse(data)
 

class BookstoreJsonView(LoginRequiredMixin, View):
    def get(self, request, id):
        bookstore = get_object_or_404(Bookstore, id=id)
        return JsonResponse({
    'name': bookstore.name,
    'location': bookstore.location, 
    'opening_year': str(bookstore.opening_year),
    'books_available': bookstore.books_available,
    'website': str(bookstore.website),
})

@login_required
def Bookstore_list(request):
    Bookstores = Bookstore.objects.all().order_by('-opening_year')
    return render(request, 'Bookstore_list.html', {'Bookstores': Bookstores})

@login_required
def Bookstore_list_ASC(request):
    Bookstores = Bookstore.objects.all().order_by('opening_year')
    return render(request, 'Bookstore_list.html', {'Bookstores': Bookstores})

@login_required
def add_Bookstore(request):
    if request.method == 'POST':
        form = BookstoreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('Bookstore_list')
    else:
        form = BookstoreForm()
    return render(request, 'add_Bookstore.html', {'form': form})

def register_view_Bookstore(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('Bookstore_list')
    else:
        form = UserCreationForm()
    return render(request, 'register_Bookstore.html', {'form': form})

def login_view_Bookstore(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('Bookstore_list')
        else:
            return render(request, 'login_Bookstore.html', {'error': 'Неверные данные!'})
    return render(request, 'login_Bookstore.html')

def logout_view_Bookstore(request):
    logout(request)
    return redirect('login_Bookstore')


