from django.views.generic import TemplateView, RedirectView
from django.shortcuts import redirect

class IndexView(TemplateView):
    template_name = 'portfolio/index.html'

class AboutView(TemplateView):
    template_name = 'portfolio/about3.html'

class ProjectsView(TemplateView):
    template_name = 'portfolio/projects.html'

class BlogView(TemplateView):
    template_name = 'portfolio/blogs.html'

    def post(self, request, *args, **kwargs):
        return redirect('blog3:blog_list')  

class ContactView(TemplateView):
    template_name = 'portfolio/contact3.html'

class LoginView(TemplateView):
    template_name = 'portfolio/login.html'

class RegisterView(TemplateView):
    template_name = 'portfolio/register.html'