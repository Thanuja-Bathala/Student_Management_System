
from django.contrib import admin
from django.urls import path
from minapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.home, name='home'), 
    path('add/', views.add_student, name='add_student'),
    path('update/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),  
]

