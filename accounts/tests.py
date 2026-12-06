from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from accounts.forms import SchoolUserCreationForm

UserModel = get_user_model()


class RegistrationTests(TestCase):
    def test_form_normalizes_latin_class_group(self):
        form = SchoolUserCreationForm(data={
            'username': 'maria',
            'password1': 'Kuhnia2026!',
            'password2': 'Kuhnia2026!',
            'class_group': '10b',
        })
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['class_group'], '10В')

    def test_form_rejects_invalid_class_group(self):
        form = SchoolUserCreationForm(data={
            'username': 'maria',
            'password1': 'Kuhnia2026!',
            'password2': 'Kuhnia2026!',
            'class_group': '15Z',
        })
        self.assertFalse(form.is_valid())


    def test_registration_adds_user_to_students_group(self):
        self.client.post(reverse('accounts:register'), {
            'username': 'ivan',
            'password1': 'Kuhnia2026!',
            'password2': 'Kuhnia2026!',
        })
        user = UserModel.objects.get(username='ivan')
        self.assertTrue(user.groups.filter(name='Ученици').exists())
