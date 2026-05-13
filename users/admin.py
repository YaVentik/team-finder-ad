from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html

from users.models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        'avatar_preview',
        'email', 'name', 'surname', 'phone', 'is_staff', 'is_active', 'id', 'projects_count'
    )
    list_filter = ('is_active', 'is_staff', 'is_superuser')
    search_fields = ('email', 'name', 'surname', 'phone')
    ordering = ('email',)
    readonly_fields = ('avatar_preview',)

    fieldsets = (
        ('Данные аккаунта', {'fields': ('email', 'password')}),
        ('Личные данные', {'fields': (
            'name', 'surname', 'phone', 'avatar',
            'avatar_preview', 'about', 'github_url'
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

    @admin.display(description='Аватар')
    def avatar_preview(self, obj):
        """Миниатюра аватара в админке."""

        if obj.avatar:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius: 50%;" />',
                obj.avatar.url
            )
        return '—'

    @admin.display(description='Количество проектов')
    def projects_count(self, obj):
        return obj.owned_projects.count()
