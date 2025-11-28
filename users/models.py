from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    avatar = models.ImageField(
        upload_to='avatars/', 
        blank=True, 
        null=True, 
        verbose_name='Аватар'
    )
    bio = models.TextField(
        max_length=500, 
        blank=True, 
        verbose_name='О себе'
    )
    birth_date = models.DateField(
        null=True, 
        blank=True, 
        verbose_name='Дата рождения'
    )
    social_link = models.URLField(
        max_length=200, 
        blank=True, 
        null=True, 
        verbose_name='Ссылка на соцсеть'
    )

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.username
