from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('idea/new/', views.submit_idea, name='submit_idea'),
    path('idea/<int:pk>/', views.idea_detail, name='idea_detail'),
    path('idea/<int:pk>/evaluate/', views.evaluate_idea, name='evaluate_idea'),
    path('admin/recognition/', views.admin_recognition, name='admin_recognition'),
]
