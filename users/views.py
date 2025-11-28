from django.shortcuts import render
from django.core.paginator import Paginator
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import CustomUserCreationForm, UserUpdateForm
from .models import CustomUser

class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/registration_form.html'
    success_url = reverse_lazy('users:login') 

class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = CustomUser
    form_class = UserUpdateForm
    template_name = 'users/profile_edit.html'

    def get_object(self):
        return self.request.user
    
    def get_success_url(self):
        return reverse('users:profile_detail', kwargs={'username': self.object.username})

class UserProfileView(DetailView):
    model = CustomUser
    template_name = 'users/profile_detail.html'
    context_object_name = 'profile_user'
    
    slug_field = 'username'
    slug_url_kwarg = 'username'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.get_object()
        
        if self.request.user == user:
            queryset = user.publications.all().order_by('-created_at')
        else:
            queryset = user.publications.filter(status='pub').order_by('-created_at')
            
        paginator = Paginator(queryset, 4) 
        
        page_number = self.request.GET.get('page')
        
        page_obj = paginator.get_page(page_number)
        
        context['publications'] = page_obj 
        context['page_obj'] = page_obj 
        
        return context
