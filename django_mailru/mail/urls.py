from django.urls import path
from . import views

app_name = 'mail'
urlpatterns = [
    path('', views.index, name='homepage'),
    path('mail/<int:id>/', views.mail, name='mail'),
    path('send_message/', views.send_message, name='send_message'),
    path('edit/<int:id>/', views.send_message, name='edit'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('basket/', views.basket, name='basket'),
    path('archive/', views.archive, name='archive'),
    path('basket/<int:id>/add/', views.basket, name='basket_add'),
    path('archive/<int:id>/add/', views.archive, name='archive_add'),
    path('archive/<int:id>/out/', views.archive, name='archive_out'),
    path('basket/<int:id>/out/', views.basket, name='basket_out')
]
