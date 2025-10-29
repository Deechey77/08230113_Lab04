from django.urls import path
from . import views

urlpatterns = [
    # restored: site root shows Learning Journey (index) and /about/ shows About Me
    path('', views.index, name='index'),
    path('about/', views.about_me, name='about_me'),
]
