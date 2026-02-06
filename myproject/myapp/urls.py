
from django.contrib import admin
from django.urls import path
from .import views
urlpatterns = [
    path('', views.index,name='index'),
    path('view_courses/', views.view_courses,name='view_courses'),
    path('add_courses/', views.add_courses,name='add_courses'),
    path('edit_courses/<int:id>/', views.edit_courses,name='edit_courses'),
    path('delete_course/<int:id>/', views.delete_course,name='delete_course'),


    path('student_details', views.student_details,name='student_details'),
    path('add_student/', views.add_student,name='add_student'),
    path('delete_student/<int:id>/', views.delete_student,name='delete_student'),
    path('edit_student/<int:id>/', views.edit_student,name='edit_student'),


]
