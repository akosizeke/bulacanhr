from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('post-register-redirect/', views.post_register_redirect, name='post_register_redirect'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('applicant/dashboard/', views.applicant_dashboard, name='applicant_dashboard'),
    # employer specific
    path('employer/login/', views.employer_login, name='employer_login'),
    path('employer/edit-profile/', views.employer_edit_profile, name='employer_edit_profile'),
]
