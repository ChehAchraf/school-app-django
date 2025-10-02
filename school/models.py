from django.db import models
from django.contrib.auth.models import User

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    image = models.ImageField(upload_to='teachers/')
    
    def __str__(self):
        return self.name

class Program(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField( max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='programes/')
    seats = models.IntegerField(default=30)
    lessons = models.IntegerField(default=40)
    hours = models.IntegerField(default=60)
    teacher = models.ForeignKey(Teacher, on_delete= models.SET_NULL, null = True, blank = True)
    
    def __str__(self):
        return self.title
    
class Event(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    time_from = models.TimeField()
    time_to = models.TimeField()
    image = models.ImageField(upload_to='events/')
    
    def __str__(self):
        return self.title
    
    
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    grade_level = models.CharField(max_length=50)
    
    
    def __str__(self):
        return self.user.username
    
class Grade(models.Model):
    user = models.ForeignKey(Student, on_delete=models.CASCADE, related_name = "grades")
    mark = models.DecimalField(max_digits=5, decimal_places=2)
    
    def __str__(self):
        return self.student.user.username
    
class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name="reviews")
    comment = models.TextField()
    created_at = models.DateField(auto_now_add = True)
    
    def __str__(self):
        return self.user.username