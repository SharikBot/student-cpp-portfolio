from django import forms
from .models import Book,Course

class BookForm(forms.ModelForm):
    class Meta:
        model=Book
        fields=['title','author','year']

class CourseForm(forms.ModelForm):
    class Meta:
        model=Course
        fields=['title','description','seats']

    def clean_seats(self):
        value=self.cleaned_data['seats']
        if not 1<=value<=30:
            raise forms.ValidationError('Допустимо от 1 до 30 мест.')
        return value
