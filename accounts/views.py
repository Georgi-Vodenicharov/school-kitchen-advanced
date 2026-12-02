from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView

from accounts.forms import SchoolUserCreationForm, ProfileEditForm


class RegisterView(CreateView):
    form_class = SchoolUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('common:home')

    def form_valid(self, form):
        response = super().form_valid(form)
        students = Group.objects.get_or_create(name='Ученици')[0]
        self.object.groups.add(students)
        login(self.request, self.object)
        return response


class SchoolLoginView(LoginView):
    template_name = 'accounts/login.html'


class SchoolLogoutView(LogoutView):
    pass


class ProfileDetailView(LoginRequiredMixin, DetailView):
    template_name = 'accounts/profile_detail.html'
    context_object_name = 'profile_user'

    def get_object(self, queryset=None):
        return self.request.user


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'accounts/profile_form.html'
    form_class = ProfileEditForm
    success_url = reverse_lazy('accounts:profile')

    def get_object(self, queryset=None):
        return self.request.user