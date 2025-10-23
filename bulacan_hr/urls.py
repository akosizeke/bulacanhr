from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from jobs.views import job_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', job_list, name='home'),  # home shows job listings (guest & logged)
    path('accounts/', include('accounts.urls')),
    path('jobs/', include('jobs.urls')),
    path('contact/', TemplateView.as_view(template_name="contact.html"), name='contact'),
    path('about/', TemplateView.as_view(template_name="about.html"), name='about'),
    path('government/', TemplateView.as_view(template_name="government.html"), name='government'),
]
