from django.db import models

class Author(models.Model):
    name=models.CharField('Автор',max_length=100)
    def __str__(self):return self.name

class Book(models.Model):
    title=models.CharField('Название',max_length=150)
    author=models.ForeignKey(Author,on_delete=models.CASCADE,verbose_name='Автор')
    year=models.PositiveIntegerField('Год')
    def __str__(self):return self.title

class Course(models.Model):
    title=models.CharField('Название',max_length=100)
    description=models.TextField('Описание')
    seats=models.PositiveSmallIntegerField('Число мест')
    def __str__(self):return self.title

class Lesson(models.Model):
    title=models.CharField('Занятие',max_length=120)
    start=models.DateTimeField('Начало')
    room=models.CharField('Аудитория',max_length=40)
    def __str__(self):return self.title
