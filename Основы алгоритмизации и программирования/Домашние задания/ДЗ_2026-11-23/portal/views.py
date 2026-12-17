from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import get_object_or_404,redirect,render
from django.views.decorators.http import require_POST
from .models import Book,Course,Lesson
from .forms import BookForm,CourseForm

def page(request,title,**data):
    return render(request,'page.html',dict(title=title,**data))

def home(request):
    return page(request,'Расписание',lessons=Lesson.objects.order_by('start'))

def signin(request):
    form=AuthenticationForm(request,data=request.POST if request.method=='POST' else None)
    if request.method=='POST' and form.is_valid():
        login(request,form.get_user())
        dest=request.GET.get('next')
        return redirect(dest if dest in ['/club/','/profile/','/courses/add/'] else '/club/' if request.user.username=='player1' else '/profile/')
    return page(request,'Вход',form=form,error='Неверный логин или пароль' if request.method=='POST' else '')

@require_POST
def signout(request):
    logout(request)
    return redirect('/login/')

@login_required
def cabinet(request):
    name=(request.user.first_name or request.user.username) if request.path=='/club/' else request.user.username
    return page(request,'Привет, '+name+'!'+(' Добро пожаловать в игровой клуб!' if request.path=='/club/' else ''))

def books(request):
    return page(request,'Мини-библиотека',books=Book.objects.select_related('author'))

def book_create(request):
    form=BookForm(request.POST if request.method=='POST' else None)
    if request.method=='POST' and form.is_valid():
        form.save()
        return redirect('/books/')
    return page(request,'Новая книга',form=form)

def courses(request):
    return page(request,'Каталог курсов',courses=Course.objects.all())

@login_required
def edit(request,pk=None):
    item=get_object_or_404(Course,pk=pk) if pk else None
    form=CourseForm(request.POST if request.method=='POST' else None,instance=item)
    if request.method=='POST' and form.is_valid():
        form.save()
        return redirect('/courses/')
    return page(request,'Карточка курса',form=form)

@login_required
@require_POST
def remove(request,pk):
    get_object_or_404(Course,pk=pk).delete()
    return redirect('/courses/')
