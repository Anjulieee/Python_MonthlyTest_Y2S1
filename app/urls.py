from django.urls import path
from app import views

urlpatterns = [
    path('', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout, name='logout'),
    path('add/', views.addStocks, name='addStocks'),
    path('edit/<int:itemid>/', views.editStocks, name='editStocks'),
    path('delete/<int:itemid>/', views.deleteStocks, name='deleteStocks')
]