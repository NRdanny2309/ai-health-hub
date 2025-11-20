from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.urls import reverse_lazy
from django.views import View
from .forms import CustomUserCreationForm

class CustomLoginView(LoginView):
    template_name = 'auth/login.html'
    redirect_authenticated_user = True
    
    def get_success_url(self):
        messages.success(self.request, f'Welcome back, {self.request.user.username}!')
        return reverse_lazy('home')
    
    def form_invalid(self, form):
        messages.error(self.request, 'Invalid username or password. Please try again.')
        return super().form_invalid(form)

class CustomLogoutView(View):
    def get(self, request):
        username = request.user.username if request.user.is_authenticated else None
        logout(request)
        if username:
            messages.success(request, f'Goodbye, {username}! You have been logged out.')
        else:
            messages.success(request, 'You have been logged out.')
        return redirect('home')
    
    def post(self, request):
        username = request.user.username if request.user.is_authenticated else None
        logout(request)
        if username:
            messages.success(request, f'Goodbye, {username}! You have been logged out.')
        else:
            messages.success(request, 'You have been logged out.')
        return redirect('home')

def register_view(request):
    if request.user.is_authenticated:
        messages.info(request, 'You are already logged in.')
        return redirect('home')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                username = form.cleaned_data.get('username')
                messages.success(request, f'🎉 Welcome to Health Hub, {username}! Your account has been created.')
                login(request, user)
                return redirect('home')
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'auth/register.html', {'form': form})
