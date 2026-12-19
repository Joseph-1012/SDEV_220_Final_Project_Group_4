from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('profile/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/new/', views.post_new, name='post_new'),
    path('filter/', views.filter, name='filter'),
    path('filtered/', views.filtered_list, name='filtered_list'),
    path('profile/<int:pk>/remove/', views.profile_remove, name='profile_remove'),
    path('profile/<int:pk>/offer/', views.send_offer_to_profile, name='send_offer_to_profile'),
    path('register/', views.create_profile, name='register'),
    path('profile/<int:pk>/offer_detail', views.offer_detail, name='offer_detail')
               ]