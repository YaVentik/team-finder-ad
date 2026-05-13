import json
from http import HTTPStatus

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from projects.forms import ProjectForm
from projects.models import Project, Skill
from projects.utils import get_project_queryset
from team_finder import constants
from users.services import paginate


def project_list(request):
    """Главная — список проектов с фильтром по навыку."""

    projects_qs = get_project_queryset().order_by('-created_at')

    active_skill = request.GET.get('skill')
    if active_skill:
        projects_qs = projects_qs.filter(skills__name=active_skill)

    all_skills = Skill.objects.all().order_by('name')
    projects = paginate(request, projects_qs)

    return render(request, 'projects/project_list.html', {
        'page_obj': projects,
        'all_skills': all_skills,
        'active_skill': active_skill,
    })


def project_detail(request, project_id):
    """Детальная страница проекта."""

    project = get_object_or_404(
        get_project_queryset(),
        id=project_id
    )
    return render(request, 'projects/project-details.html', {'project': project})


@login_required
def project_create(request):
    """Создание проекта."""
    form = ProjectForm(request.POST or None)
    if form.is_valid():
        project = form.save(commit=False)
        project.owner = request.user
        project.save()
        project.participants.add(request.user)
        return redirect('projects:project_detail', project_id=project.pk)
    return render(request, 'projects/create-project.html', {
        'form': form, 'is_edit': False
    })


@login_required
def project_edit(request, project_id):
    """Редактирование проекта."""
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    form = ProjectForm(request.POST or None, instance=project)
    if form.is_valid():
        form.save()
        return redirect('projects:project_detail', project_id=project.pk)
    return render(request, 'projects/create-project.html', {
        'form': form, 'is_edit': True
    })


@login_required
@require_POST
def project_complete(request, project_id):
    """Завершение проекта."""

    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if project.status == constants.STATUS_OPEN:
        project.status = constants.STATUS_CLOSED
        project.save()
        return JsonResponse({'status': 'ok', 'project_status': constants.STATUS_CLOSED})
    return JsonResponse({'status': 'error'}, status=HTTPStatus.BAD_REQUEST)


@login_required
@require_POST
def toggle_participate(request, project_id):
    """Присоединиться/выйти из проекта."""

    project = get_object_or_404(Project, id=project_id)

    if project.status == constants.STATUS_CLOSED:
        return JsonResponse(
            {'status': 'error', 'message': 'Проект закрыт'},
            status=HTTPStatus.BAD_REQUEST
        )

    if project.participants.filter(id=request.user.id).exists():
        project.participants.remove(request.user)
        return JsonResponse({'status': 'ok', 'participant': False})

    project.participants.add(request.user)
    return JsonResponse({'status': 'ok', 'participant': True})


def skill_autocomplete(request):
    """Автодополнение навыков."""

    query = request.GET.get('q', '')
    skills = Skill.objects.filter(
        name__istartswith=query
    ).order_by('name')[:constants.SKILLS_AUTOCOMPLETE_LIMIT]
    return JsonResponse([
        {'id': skill.id, 'name': skill.name} for skill in skills
    ], safe=False)


@login_required
def add_skill(request, project_id):
    """Добавление навыка проекту."""
    project = get_object_or_404(Project, id=project_id)

    if request.user != project.owner:
        return JsonResponse({'error': 'Forbidden'}, status=HTTPStatus.FORBIDDEN)

    data = json.loads(request.body)

    skill_id = data.get('skill_id')
    name = data.get('name')
    created, added = False, False

    if skill_id:
        skill = get_object_or_404(Skill, id=skill_id)
    elif name:
        skill, created = Skill.objects.get_or_create(name=name.strip())
    else:
        return JsonResponse({'error': 'Bad request'}, status=HTTPStatus.BAD_REQUEST)

    if not project.skills.filter(id=skill.id).exists():
        project.skills.add(skill)
        added = True

    return JsonResponse({
        'skill_id': skill.id,
        'name': skill.name,
        'created': created,
        'added': added,
    })


@login_required
def remove_skill(request, project_id, skill_id):
    """Удаление навыка из проекта."""
    project = get_object_or_404(Project, id=project_id)

    if request.user != project.owner:
        return JsonResponse({'error': 'Forbidden'}, status=HTTPStatus.FORBIDDEN)

    skill = get_object_or_404(Skill, id=skill_id)
    project.skills.remove(skill)
    return JsonResponse({'status': 'ok'})
