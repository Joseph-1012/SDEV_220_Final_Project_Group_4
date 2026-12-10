from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('profile/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/new/', views.post_new, name='post_new'),
    path('filter/', views.filter, name='filter'),
    path('filtered/', views.filtered_list, name='filtered_list'),
               ]