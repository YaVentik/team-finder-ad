from projects.models import Project


def get_project_queryset():
    """Базовый QuerySet проектов с оптимизированными запросами."""

    return (
        Project.objects
        .select_related('owner')
        .prefetch_related('participants', 'skills')
    )
