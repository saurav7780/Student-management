from django.db import models
class Student(models.Model):
    first_name=models.CharField(max_length=25)
    last_name=models.CharField(max_length=25)
    age=models.IntegerField()
    email=models.EmailField()
    enrollment_date=models.DateField()
    photo=models.ImageField(upload_to='stu_img/')
    receipt=models.FileField(upload_to='stu_File/')



