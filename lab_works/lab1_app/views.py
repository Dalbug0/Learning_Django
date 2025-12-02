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

import logging

logger = logging.getLogger('lab1_app')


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
    sort = request.GET.get('sort') or request.COOKIES.get('sort') or '-opening_year'
    Bookstores = Bookstore.objects.all().order_by("-opening_year")

    visits = request.session.get('visits', 0)

    response = render(request, 'Bookstore_list.html', {
        'Bookstores': Bookstores,
        'sort': sort,
        'visits': visits,
    })

    if 'sort' in request.GET:
        response.set_cookie('sort', sort, max_age=7*24*60*60, httponly=True, samesite='Lax')
        logger.info(f"User={request.user} set sort={sort}")

    return response

    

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

@login_required
def edit_Bookstore(request, id):
    bookstore = get_object_or_404(Bookstore, id=id)
    if request.method == "POST":
        form = BookstoreForm(request.POST, instance=bookstore)
        if form.is_valid():
            form.save()
            logger.info(f"User={request.user} edited bookstore={bookstore.name}")
            return redirect('Bookstore_detail', id=bookstore.id)
    else:
        form = BookstoreForm(instance=bookstore)
    return render(request, 'edit_Bookstore.html', {'form': form, 'bookstore': bookstore})

@login_required
def delete_Bookstore(request, id):
    bookstore = get_object_or_404(Bookstore, id=id)
    if request.method == "POST":
        logger.warning(f"User={request.user} deleted bookstore={bookstore.name}")
        bookstore.delete()
        return redirect('Bookstore_list')
    return render(request, 'delete_Bookstore.html', {'bookstore': bookstore})


def register_view_Bookstore(request):
    request.session['visits'] = request.session.get('visits', 0) + 1

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            logger.info(f"User={user.username} registered")
            return redirect('Bookstore_list')
    else:
        form = UserCreationForm()
    return render(request, 'register_Bookstore.html', {'form': form})

def login_view_Bookstore(request):
    request.session['visits'] = request.session.get('visits', 0) + 1

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            logger.info(f"User={user.username} logged in")
            return redirect('Bookstore_list')
        else:
            logger.warning(f"Login failed username={username}")
            return render(request, 'login_Bookstore.html', {'error': 'Неверные данные!'})
    return render(request, 'login_Bookstore.html')


def logout_view_Bookstore(request):
    logger.info(f"User={request.user} logged out")
    logout(request)
    return redirect('login_Bookstore')


@login_required
def cart_view(request):
    cart = request.session.get('cart', {})
    Bookstores = Bookstore.objects.filter(id__in=cart.keys()) if cart else []
    return render(request, 'cart.html', {'Bookstores': Bookstores, 'cart': cart})


@login_required
def cart_add(request, Bookstore_id):
    bookstore = get_object_or_404(Bookstore, pk=Bookstore_id)
    cart = request.session.get('cart', {})
    cart[str(bookstore.id)] = cart.get(str(bookstore.id), 0) + 1
    request.session['cart'] = cart
    logger.info(f"User={request.user} added bookstore={bookstore.name} to cart?")
    return redirect('cart_view')


@login_required
def cart_remove(request, Bookstore_id):
    cart = request.session.get('cart', {})
    if str(Bookstore_id) in cart:
        del cart[str(Bookstore_id)]
        request.session['cart'] = cart
        logger.warning(f"User={request.user} removed Bookstore_id={Bookstore_id} from cart")
    return redirect('cart_view')


def set_currency(request, code):
    response = redirect(request.META.get('HTTP_REFERER', 'Bookstore_list'))
    response.set_cookie(
        'currency', code,
    )
    
    currency = request.COOKIES.get('currency', 'BYN')
    logger.info(f"Current currency cookie={currency}")

    return response