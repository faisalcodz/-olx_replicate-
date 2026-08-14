from django.urls import path
from . import views

urlpatterns = [
    path('', views.phone_list_view, name='phone_list'),
    path('my/', views.my_phones_view, name='my_phones'),
    path('add/', views.phone_create_view, name='phone_create'),
    path('<int:pk>/', views.phone_detail_view, name='phone_detail'),
    path('<int:pk>/edit/', views.phone_edit_view, name='phone_edit'),
    path('<int:pk>/delete/', views.phone_delete_view, name='phone_delete'),
]
