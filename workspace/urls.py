from django.urls import path
from . import views 
from .views import TaskListAPIView
from .views import TaskDetailAPIView

urlpatterns=[
    #path(route, view, name)
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create-task/', views.create_task, name='create_task'),
    path('tasks/',views.TaskListView.as_view(), name='task_list'),
    path('tasks/<int:task_id>/', views.task_detail, name='task_detail'),
    path('tasks/<int:task_id>/update/', views.update_task, name='update_task'),
    path('tasks/<int:task_id>/delete/', views.delete_task, name='delete_task'),
    path('api/tasks/', TaskListAPIView.as_view(), name='api_task_list'),
    path('api/tasks/<int:task_id>/', TaskDetailAPIView.as_view(), name='api_task_detail'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]