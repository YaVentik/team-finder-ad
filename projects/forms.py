from django import forms

from .models import Project
from team_finder import constants
from users.utils import GitHubUrlValidator


class ProjectForm(GitHubUrlValidator, forms.ModelForm):
    """Форма создания и редактирования проекта."""

    class Meta:
        model = Project
        fields = ('name', 'description', 'github_url', 'status')
        widgets = {
            'status': forms.Select(choices=constants.STATUS_CHOICES),
        }
        labels = {
            'name': 'Название',
            'description': 'Описание',
            'github_url': 'Ссылка на GitHub',
            'status': 'Статус',
        }
