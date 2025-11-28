from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {'fields': ('avatar', 'bio', 'birth_date', 'social_link')}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('avatar', 'bio', 'birth_date', 'social_link')}),
    )
    
    list_display = ['username', 'email', 'is_staff', 'birth_date']

admin.site.register(CustomUser, CustomUserAdmin)
