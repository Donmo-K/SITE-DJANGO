from django.urls import path
from django.views.generic import TemplateView
from django.views import View
from .views import (
    RegisterView, LoginView, LogoutView, DashboardView,
    BlogCreateView, BlogListView, BlogDetailView, BlogDeleteView, ContactView
)
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
    path('services/', TemplateView.as_view(template_name='services.html'), name='services'),
    path('services/produits/', TemplateView.as_view(template_name='blog_produits.html'), name='blog_produits'),
    path('services/technique/', TemplateView.as_view(template_name='blog_technique.html'), name='blog_technique'),
    path('services/livraison/', TemplateView.as_view(template_name='blog_livraison.html'), name='blog_livraison'),
    path('projects/', TemplateView.as_view(template_name='projects.html'), name='projects'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('blog/create/', BlogCreateView.as_view(), name='blog_create'),
    path('blog/', BlogListView.as_view(), name='blog_list'),
    path('blog/<uuid:pk>/', BlogDetailView.as_view(), name='blog_detail'),
    path('blog/<uuid:pk>/delete/', BlogDeleteView.as_view(), name='blog_delete'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)