from django.urls import path
from . import views

from rest_framework.routers import DefaultRouter
from .views_api import BookstoreViewSet


router = DefaultRouter()
router.register(r'api/Bookstores', BookstoreViewSet)

urlpatterns = [
    path('movie/<int:id>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:id>/json/', views.movie_json, name='movie_json'),
    path('movie/<int:id>/json/class/', views.MovieJsonView.as_view(), name='movie_json_class'),
    path('movies/', views.movie_list, name='movie_list'),
    path('movie/add/', views.add_movie, name="add_movie"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),



    path('Pet/<int:id>/', views.Pet_detail, name='Pet_detail'),
    path('Pet/<int:id>/json/', views.Pet_json, name='Pet_json'),
    path('Pet/<int:id>/json/class/', views.PetJsonView.as_view(), name='Pet_json_class'),

    path('Bookstore/<int:id>/', views.Bookstore_detail, name='Bookstore_detail'),
    path('Bookstore/<int:id>/json/', views.Bookstore_json, name='Bookstore_json'),
    path('Bookstore/<int:id>/json/class/', views.BookstoreJsonView.as_view(), name='Bookstore_json_class'),
    path('Bookstores/', views.Bookstore_list, name='Bookstore_list'),
    path('~Bookstores/', views.Bookstore_list_ASC, name='Bookstore_list_ASC'),
    path('Bookstore/add/', views.add_Bookstore, name="add_Bookstore"),
    path('Bookstore/edit/<int:id>/', views.edit_Bookstore, name='edit_Bookstore'),
    path('Bookstore/delete/<int:id>/', views.delete_Bookstore, name='delete_Bookstore'),
    path("login_Bookstore/", views.login_view_Bookstore, name="login_Bookstore"),
    path("logout_Bookstore/", views.logout_view_Bookstore, name="logout_Bookstore"),
    path("register_Bookstore/", views.register_view_Bookstore, name="register_Bookstore"),

    path('cart/', views.cart_view, name="cart_view"),
    path('cart/add/<int:Bookstore_id>/', views.cart_add, name="cart_add"),
    path('cart/remove/<int:Bookstore_id>/', views.cart_remove, name="cart_remove"),
    path('currency/<str:code>/', views.set_currency, name='set_currency'),
]

urlpatterns += router.urls