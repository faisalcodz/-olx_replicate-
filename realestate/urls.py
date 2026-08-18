from django.urls import path
from . import views

urlpatterns = [
    path('', views.realestate_list_view, name='realestate_list'),
    path('my/', views.my_realestate_view, name='my_realestate'),
    path('add/', views.realestate_create_view, name='realestate_create'),
    path('<int:pk>/', views.realestate_detail_view, name='realestate_detail'),
    path('<int:pk>/edit/', views.realestate_edit_view, name='realestate_edit'),
    path('<int:pk>/delete/', views.realestate_delete_view, name='realestate_delete'),
]
