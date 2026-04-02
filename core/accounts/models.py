from django.db import models
from django.contrib.auth.models import AbstractUser


class GenderChoice(models.Choices):
    male = 'male'
    female = 'female'


class Account(AbstractUser):
    age = models.IntegerField(default=0, verbose_name="Возраст")
    avatar = models.FileField(upload_to="avatar", blank=True, verbose_name="Аватар")
    gender = models.CharField(
        max_length=10,
        choices=GenderChoice.choices,
        blank=True,
        verbose_name="Пол"
    )

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='account_set',
        blank=True,
        verbose_name='groups'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='account_set',
        blank=True,
        verbose_name='user permissions'
    )

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "Аккаунт"
        verbose_name_plural = "Аккаунты"