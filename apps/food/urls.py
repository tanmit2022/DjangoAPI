# Create your views here.
from django.urls import path
from .views import getFood
urlpatterns = [
    path('get-food/', getFood),

    
    ]