from django.contrib import admin
from .models import Author,Book,Course,Lesson
admin.site.register([Author,Book,Course,Lesson])
