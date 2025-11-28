import os
from django.db import models
from django.conf import settings
from django.urls import reverse
from pytils.translit import slugify
from django.core.exceptions import ValidationError

class Category(models.Model):
    name = models.CharField("Название", max_length=100)
    slug = models.SlugField(unique=True, verbose_name="URL")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField("Тег", max_length=50)
    slug = models.SlugField(unique=True, verbose_name="URL")

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"

    def __str__(self):
        return self.name

class Publication(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Черновик'),
        ('pub', 'Опубликовано'),
    )

    title = models.CharField("Заголовок", max_length=255)
    slug = models.SlugField("URL", unique=True, max_length=255, blank=True)
    
    short_description = models.TextField("Краткое описание", max_length=500, help_text="Для отображения в списке статей")
    file = models.FileField(
        "Файл публикации", 
        upload_to='publications/files/%Y/%m/', 
        blank=True, 
        null=True,
        help_text="Загрузите PDF или DOCX файл"
    )
    
    content = models.TextField("Полный текст", blank=True)
    image = models.ImageField("Обложка", upload_to='publications/images/%Y/%m/', blank=True)
    
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        verbose_name="Автор",
        related_name='publications'
    )
    category = models.ForeignKey(
        Category, 
        on_delete=models.PROTECT, 
        verbose_name="Категория",
        related_name='publications'
    )
    tags = models.ManyToManyField(Tag, blank=True, verbose_name="Теги", related_name='publications')
    
    status = models.CharField("Статус", max_length=5, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField("Дата обновления", auto_now=True)

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('library:publication_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
        
    def delete(self, *args, **kwargs):
        if self.file:
            if os.path.isfile(self.file.path):
                os.remove(self.file.path)
        super().delete(*args, **kwargs)

    def clean(self):
        super().clean()
        if not self.content and not self.file:
            raise ValidationError('Публикация должна содержать хотя бы полный текст или прикрепленный файл.')