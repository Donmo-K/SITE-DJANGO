from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import User, Blog
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
import logging
logger = logging.getLogger(__name__)

class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

class RegisterView(View):
    template_name = 'register.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        email = request.POST.get('email')
        name = request.POST.get('name')
        surname = request.POST.get('surname')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        try:
            user = User.objects.create_user(
                email=email,
                name=name,
                surname=surname,
                phone_number=phone_number,
                password=password
            )
            login(request, user)
            messages.success(request, "Registration successful! Welcome!")
            return redirect('blog_list')
        except ValueError as e:
            messages.error(request, str(e))
            return render(request, self.template_name)

class LoginView(View):
    template_name = 'login.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('blog_list')
        else:
            messages.error(request, "Invalid email or password.")
            return render(request, self.template_name)

class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, "Logged out successfully!")
        return redirect('login')

class DashboardView(LoginRequiredMixin, AdminRequiredMixin, View):
    template_name = 'admin.html'

    def get(self, request):
        return render(request, self.template_name)

class BlogCreateView(LoginRequiredMixin, AdminRequiredMixin, View):
    template_name = 'blog.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')
        try:
            Blog.objects.create(
                title=title,
                content=content,
                image=image,
                author=request.user
            )
            messages.success(request, "Blog created successfully!")
            return redirect('blog_list')
        except Exception as e:
            messages.error(request, f"Error creating blog: {str(e)}")
            return render(request, self.template_name)

class BlogListView(View):
    template_name = 'blog_list.html'

    def get(self, request):
        blogs = Blog.objects.all().order_by('-created_at')
        return render(request, self.template_name, {'blogs': blogs})

class BlogDetailView(View):
    template_name = 'blog_list_detail.html'

    def get(self, request, pk):
        blog = get_object_or_404(Blog, id=pk)
        return render(request, self.template_name, {'blog': blog})

class BlogDeleteView(LoginRequiredMixin, AdminRequiredMixin, View):
    def post(self, request, pk):
        blog = get_object_or_404(Blog, id=pk)
        try:
            blog.delete()
            messages.success(request, "Blog deleted successfully!")
        except Exception as e:
            messages.error(request, f"Error deleting blog: {str(e)}")
        return HttpResponseRedirect(reverse('blog_list'))


class ContactView(View):
    template_name = 'contact.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if not all([name, email, subject, message]):
            messages.error(request, "Veuillez remplir tous les champs du formulaire.")
            return render(request, self.template_name)

        try:
            full_message = f"Message de : {name} <{email}>\n\n{message}"
            send_mail(
                subject=subject,
                message=full_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.ADMIN_EMAIL],  # Set this to your admin
                fail_silently=False,
            )
            messages.success(request, "Votre message a été envoyé avec succès !")
            return redirect('contact')
        except Exception as e:
            messages.error(request, f"Erreur lors de l'envoi du message : {str(e)}")
            return render(request, self.template_name)
        
# class Home2(View):

#     template_name="home.html"

#     def get(self, request):
#         return render(request, self.template_name)
    
    