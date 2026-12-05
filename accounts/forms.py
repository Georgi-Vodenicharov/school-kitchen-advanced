from django import forms
from django.contrib.auth.forms import UserCreationForm
from common.validators import normalize_class_group
from accounts.models import SchoolUser


class SchoolUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = SchoolUser
        fields = ('username', 'first_name', 'last_name', 'email', 'class_group')
        labels = {'username': 'Потребителско име', 'first_name': 'Име',
                  'last_name': 'Фамилия', 'email': 'Имейл', 'class_group': 'Клас'}
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Иван'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Петров'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ivan@example.com'}),
            'class_group': forms.TextInput(attrs={'placeholder': '10Б'}),
        }

    def clean_class_group(self):
        return normalize_class_group(self.cleaned_data['class_group'])


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = SchoolUser
        fields = ('username', 'first_name', 'last_name', 'email', 'class_group', 'avatar')
        labels = {'username': 'Потребителско име', 'first_name': 'Име',
                  'last_name': 'Фамилия', 'email': 'Имейл', 'class_group': 'Клас',
                  'avatar': 'Профилна снимка'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].disabled = True

    def clean_class_group(self):
        return normalize_class_group(self.cleaned_data['class_group'])
