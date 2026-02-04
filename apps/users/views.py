from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import RegisterForm

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Account created! Please sign in.')
        return response