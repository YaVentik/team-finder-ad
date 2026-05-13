from django.contrib.auth import (
    get_user_model, login, logout, update_session_auth_hash
)
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from users.forms import LoginForm, PasswordChangeForm, ProfileEditForm, RegisterForm
from users.services import paginate

User = get_user_model()


def register_view(request):
    """Регистрация нового пользователя."""

    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('projects:project_list')
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    """Вход в аккаунт."""

    form = LoginForm(request, data=request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        return redirect('projects:project_list')
    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    """Выход из аккаунта."""

    logout(request)
    return redirect('projects:project_list')


def user_list(request):
    """Список всех пользователей с пагинацией."""

    users_qs = User.objects.all().order_by('id')
    page = paginate(request, users_qs)
    return render(request, 'users/participants.html', {
        'page_obj': page,
    })


def user_detail(request, user_id):
    """Детальная страница пользователя."""

    user_obj = get_object_or_404(
        User.objects.prefetch_related('owned_projects', 'participated_projects'),
        id=user_id
    )
    return render(request, 'users/user-details.html', {'user': user_obj})


@login_required
def edit_profile(request):
    """Редактирование своего профиля."""

    form = ProfileEditForm(
        request.POST or None,
        request.FILES or None,
        instance=request.user
    )
    if form.is_valid():
        form.save()
        return redirect('users:user_detail', user_id=request.user.pk)
    return render(request, 'users/edit_profile.html', {'form': form})


@login_required
def change_password(request):
    """Смена пароля."""

    form = PasswordChangeForm(request.POST or None)
    if form.is_valid():
        user = request.user
        if user.check_password(form.cleaned_data['old_password']):
            user.set_password(form.cleaned_data['new_password1'])
            user.save()
            update_session_auth_hash(request, user)
            return redirect('users:user_detail', user_id=user.pk)
        form.add_error('old_password', 'Неверный пароль')
    return render(request, 'users/change_password.html', {'form': form})
