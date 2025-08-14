from django.urls import path
from todoapp import views

urlpatterns = [
    path('tasks/', views.get_task,name='getlist'),
    path('changestat/<int:pk>', views.ChangeStat,name='ChangeStat'),

    path('add/', views.add_task,name='addTask'),
    path('deleteTask/<int:pk>', views.delete_task,name='deleteTask'),

    
  
]