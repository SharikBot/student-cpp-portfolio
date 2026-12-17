from django.urls import path
from django.contrib import admin
from . import views as v
urlpatterns=[
    path('admin/',admin.site.urls),path('',v.cabinet),
    path('login/',v.signin),path('logout/',v.signout),
    path('profile/',v.cabinet),path('club/',v.cabinet),
    path('books/',v.books),path('books/add/',v.book_create),
    path('courses/',v.courses),path('courses/add/',v.edit),
    path('courses/<int:pk>/edit/',v.edit),path('courses/<int:pk>/delete/',v.remove)
]
