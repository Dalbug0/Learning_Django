from django.db import models
from datetime import date

class Movie(models.Model):
    title = models.CharField(max_length=200, unique=True) 
    director = models.CharField(max_length=100) 
    release_year = models.IntegerField()
    genre = models.CharField(max_length=50)
    duration = models.IntegerField(help_text="Продолжительность в минутах")


    def  __str__ (self):
        return f"{self.title} ({self.release_year})"


class Pet(models.Model):

        name = models.CharField(max_length=200, unique=True) 
        species = models.IntegerField("Вид")
        breed = models.CharField(max_length=200) 
        birth_date = models.DateField()
        owner_name = models.CharField(max_length=200) 

        def  __str__ (self):
            return f"{self.name} ({self.birth_date})"

        @property
        def age_years(self):
            today = date.today()
            years = today.year - self.birth_date.year
            if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
                years -= 1
            return years

        @property
        def age_months(self):
            today = date.today()
            months = (today.month - self.birth_date.month) % 12
            if today.day < self.birth_date.day:
                months = (months - 1) % 12
            return months



class Bookstore(models.Model):
    name = models.CharField("Название книжного магазниа", max_length=200, unique=True) 
    location = models.CharField("Адрес", max_length=100,) 
    opening_year = models.DateField("Дата открытия: ")
    books_available = models.IntegerField("Книг доступно: ")
    website = models.CharField("Адрес официального сайта: ")


    def  __str__ (self):
        return f"{self.name} ({self.location})"