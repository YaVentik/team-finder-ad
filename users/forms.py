from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm

from team_finder import constants
from .utils import GitHubUrlValidator, normalize_phone

User = get_user_model()


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Пароль"
    )

    class Meta:
        model = User
        fields = ('email', 'name', 'surname', 'password')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class ProfileEditForm(GitHubUrlValidator, forms.ModelForm):
    """Форма редактирования профиля."""

    phone = forms.CharField(
        max_length=constants.MAX_LENGTH_PHONE,
        label="Телефон"
    )

    class Meta:
        model = User
        fields = ('avatar', 'name', 'surname', 'about', 'phone', 'github_url')
        widgets = {'avatar': forms.FileInput()}
        labels = {
            'about': 'О себе',
            'github_url': 'GitHub',
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '')
        normalized = normalize_phone(phone)
        if normalized is None:
            raise forms.ValidationError(
                "Формат: +7XXXXXXXXXX или 8XXXXXXXXXX"
            )
        exists = User.objects.filter(phone=normalized).exclude(pk=self.instance.pk)
        if exists.exists():
            raise forms.ValidationError("Телефон уже занят")
        return normalized


class PasswordChangeForm(forms.Form):
    """Форма смены пароля."""

    old_password = forms.CharField(
        widget=forms.PasswordInput, label="Старый пароль"
    )
    new_password1 = forms.CharField(
        widget=forms.PasswordInput, label="Новый пароль"
    )
    new_password2 = forms.CharField(
        widget=forms.PasswordInput, label="Повторите пароль"
    )

    def clean(self):
        data = super().clean()
        p1 = data.get('new_password1')
        p2 = data.get('new_password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Новые пароли не совпадают")
        return data


class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={'name': 'email'})
    )
