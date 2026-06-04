from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name =  models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name

class Food(models.Model):
    name = models.CharField(max_length=255)
    text = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    views = models.IntegerField(default=0)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='foods')

    def __str__(self):
        return self.name

class Comment(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.text

class Reservation(models.Model):
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    people_count = models.PositiveIntegerField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

