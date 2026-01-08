from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list, name='todo_list'),
    path('complete/<int:id>/', views.todo_complete, name='todo_complete'),
    path('delete/<int:id>/', views.todo_delete, name='todo_delete'),
]
