from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('detail/<int:pk>/', views.job_detail, name='job_detail'),
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('employer/job/create/', views.job_create, name='job_create'),
    path('employer/job/<int:pk>/edit/', views.job_edit, name='job_edit'),
    path('employer/job/<int:pk>/delete/', views.job_delete, name='job_delete'),
]
