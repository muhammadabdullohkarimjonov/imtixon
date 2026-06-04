from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Food, Category, Comment, Reservation
from .forms import CommentForm, ReservationForm


def home(request):
    categories = Category.objects.all()
    foods = Food.objects.all().order_by('-created')
    sort = request.GET.get('sort')

    if sort == 'asc':
        foods = foods.order_by('price')
    elif sort == 'desc':
        foods = foods.order_by('-price')

    context = {
        'categories': categories,
        'foods': foods,
        'title': 'Oshxona'
    }
    return render(request, 'foods/index.html', context)

def food_detail(request, food_id):
    food = get_object_or_404(Food, id=food_id)
    comments = Comment.objects.filter(food=food).order_by('-created')

    context = {
        'food': food,
        'comments': comments,
        'form': CommentForm()
    }
    return render(request, 'foods/detail.html', context)


def food_by_category(request, category_id):
    categories = Category.objects.all()
    category = get_object_or_404(Category,id=category_id)
    foods = Food.objects.filter(category=category).order_by('-created')

    context = {
        'categories': categories,
        'foods': foods,
        'title': category.name
    }
    return render(request,'foods/index.html', context)

def reservation(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ReservationForm()

    context = {
        'form': form
    }
    return render(request,'foods/reservation.html', context)

@login_required(login_url='home')
def save_comment(request, food_id: int):
    food = get_object_or_404(Food, id=food_id)
    if request.method == 'POST':
        form = CommentForm(data=request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.food = food
            comment.user = request.user
            comment.save()
    return redirect('foods/detail.html', food_id=food.pk)
