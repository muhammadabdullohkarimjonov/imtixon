from django.urls import path
from .views import home, food_detail, food_by_category, save_comment, reservation

urlpatterns = [
    path('', home, name='home'),
    path('food/<int:food_id>/', food_detail, name='food_detail'),
    path('category/<int:category_id>/',food_by_category, name='food_by_category'),
    path('food/<int:food_id>/comment/', save_comment, name='save_comment'),
    path('reservation/', reservation,name='reservation'),
]