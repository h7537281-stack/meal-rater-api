from django.urls import path
from rest_framework import routers
from django.conf.urls import include
from .views import MealViewSet ,RatingViewSet,UserViewSet

routers=routers.DefaultRouter()
routers.register('users',UserViewSet)
routers.register('meals',MealViewSet)
routers.register('ratings',RatingViewSet)

urlpatterns = [
    path('', include(routers.urls)),
    
    
   

]