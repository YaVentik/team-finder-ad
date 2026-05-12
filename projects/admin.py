from django.contrib import admin

from .models import Project, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)  # добавить


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'owner', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'skills')
    search_fields = ('name', 'description', 'owner__email')
    raw_id_fields = ('owner',)
    filter_horizontal = ('participants', 'skills')  # ← добавить skills
    date_hierarchy = 'created_at'
    fieldsets = (
        (None, {'fields': ('name', 'description', 'status')}),
        ('Участники', {'fields': ('owner', 'participants')}),
        ('Ссылки и навыки', {'fields': ('github_url', 'skills')}),
    )
