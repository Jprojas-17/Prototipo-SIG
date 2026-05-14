from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('geo/', views.geom, name="geomap"),
]