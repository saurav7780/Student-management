from django.urls import path
from .views import create_student, show_student, update_student, delete


urlpatterns=[
    path('create-student/',create_student,name='create_steudent_url'),
    path('show/',show_student,name='show_student_url'),
    path('update/<int:pk>/',update_student,name='update_student_url'),
    path('delete/<int:pk>/',delete,name='delete_url')
]