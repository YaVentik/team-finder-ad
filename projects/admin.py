from django.contrib import admin

from projects.models import Project, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'owner', 'status',
                    'participants_count', 'skills_list',
                    'created_at')
    list_editable = ('status',)
    list_filter = ('status', 'created_at', 'skills')
    search_fields = ('name', 'description', 'owner__email')
    raw_id_fields = ('owner',)
    filter_horizontal = ('participants', 'skills')
    date_hierarchy = 'created_at'
    fieldsets = (
        (None, {'fields': ('name', 'description', 'status')}),
        ('Участники', {'fields': ('owner', 'participants')}),
        ('Ссылки и навыки', {'fields': ('github_url', 'skills')}),
    )

    @admin.display(description='Участников')
    def participants_count(self, obj):
        return obj.participants.count()

    @admin.display(description='Навыки')
    def skills_list(self, obj):
        return ', '.join(s.name for s in obj.skills.all())
