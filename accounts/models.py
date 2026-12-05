from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models


class SchoolUser(AbstractUser):
    class_group = models.CharField(
        max_length=3,
        blank=True,
        validators=[RegexValidator(
            r'^(8|9|10|11|12)[А-Е]$',
            'Въведи клас във формат 8А–12Е, например 10Б.',
        )],
        help_text='Само за ученици. Персоналът на кухнята оставя полето празно.',
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True)

    def __str__(self):
        return self.username
