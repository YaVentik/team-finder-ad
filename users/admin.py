from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib import admin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        'email', 'name', 'surname', 'phone', 'is_staff', 'is_active', 'id', 'projects_count'
    )
    list_filter = ('is_active', 'is_staff', 'is_superuser')
    search_fields = ('email', 'name', 'surname', 'phone')
    ordering = ('email',)

    fieldsets = (
        ('Данные аккаунта', {'fields': ('email', 'password')}),
        ('Личные данные', {'fields': (
            'name', 'surname', 'phone', 'avatar', 'about', 'github_url'
        )}),
        ('Права доступа', {'fields': (
            'is_active', 'is_staff', 'is_superuser',
            'groups', 'user_permissions'
        )}),
        ('Дата', {'fields': ('last_login',)}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'name', 'surname', 'phone', 'password'),
        }),
    )

    filter_horizontal = ('groups', 'user_permissions')

    def projects_count(self, obj):
        return obj.owned_projects.count()

    projects_count.short_description = 'Количество проектов'
