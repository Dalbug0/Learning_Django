from datetime import date
from django.core.validators import URLValidator
from django.core.exceptions import ValidationError

from django import forms
from .models import Movie, Bookstore

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = '__all__'

    def clean_release_year(self):
        year = self.cleaned_data['release_year']
        if year < 1888 or year > 2100:
            raise forms.ValidationError("Год выпуска должен быть в пределах 1888-2100.")
        return year

    def clean_duration(self):
        duration = self.cleaned_data['duration']
        if duration <= 0:
            raise forms.ValidationError("Продолжительность должна быть положительной.")
        return duration



class BookstoreForm(forms.ModelForm):
    class Meta:
        model = Bookstore
        fields = '__all__'
        widgets = {
            'opening_year': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_opening_year(self):
        opening_year = self.cleaned_data['opening_year']  # datetime.date
        current_year = date.today()
        if opening_year < date(1888, 1, 1) or opening_year > current_year:
            raise forms.ValidationError(
                f"Год выпуска должен быть в пределах 1888–{current_year}."
            )
        return opening_year


    def clean_website(self):
        website = self.cleaned_data.get('website')
        if website:
            validator = URLValidator()
            try:
                validator(website)
            except ValidationError:
                raise forms.ValidationError("Адрес не валиден. Укажите корректный URL (например, https://example.com).")
        return website