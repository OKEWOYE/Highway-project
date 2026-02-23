from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='index'),  
    path('index/', views.index, name='index'),
    path('masonry/', views.masonry, name='masonry'),
    path('grid/', views.grid, name='grid'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('single-post/', views.single_post, name='single_post'),
]
   
    
    


