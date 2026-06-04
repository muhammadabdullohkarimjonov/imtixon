from django.contrib import admin
from .models import Category, Food, Comment, Reservation

admin.site.register(Category)
admin.site.register(Food)
admin.site.register(Comment)
admin.site.register(Reservation)
