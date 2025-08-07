from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('about3/', views.AboutView.as_view(), name='about3'),
    path('projects/', views.ProjectsView.as_view(), name='projects'),
    path('blogs/', views.BlogView.as_view(), name='blogs'),
    path('contact3/', views.ContactView.as_view(), name='contact3'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('register/', views.RegisterView.as_view(), name='register'),
]