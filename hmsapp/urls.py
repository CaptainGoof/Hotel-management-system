from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name= 'dashboard'),
    path('rooms/', views.rooms, name='rooms'),
    path('create/', views.create, name='create'),
    path('create1/', views.create1, name='create1'),
    path('page/', views.page, name='page'),
    path('page1/', views.page1, name='page1'),
    path('page2/', views.page2, name='page2')
    
]
