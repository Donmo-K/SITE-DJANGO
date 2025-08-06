# from django.shortcuts import render

# from django.views.generic import TemplateView
# from django.views import View
# from django.shortcuts import render, redirect
# from django.urls import reverse_lazy

# # Vue pour la page d'accueil
# class HomeView(TemplateView):
#     template_name = 'home.html'

# # Vue pour la page À propos
# class AboutView(TemplateView):
#     template_name = 'about.html'

# # Vue pour la page Services
# class ServicesView(TemplateView):
#     template_name = 'services.html'

# # Vue pour la page Projets
# class ProjectsView(TemplateView):
#     template_name = 'projects.html'

# # Vue pour la page Blog
# class BlogView(TemplateView):
#     template_name = 'blog.html'

# # Vue pour la page Contact
# class ContactView(TemplateView):
#     template_name = 'contact.html'

# # Vue pour la page de connexion
# class LoginView(TemplateView):
#     template_name = 'login.html'

# # Vue pour la page d'inscription (redirige vers la connexion)
# class RegisterView(View):
#     def get(self, request):
#         return redirect(reverse_lazy('login'))
