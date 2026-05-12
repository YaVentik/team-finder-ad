from team_finder import constants
from django import forms


class GitHubUrlValidator:
    """Валидатор для проверки ссылки на GitHub."""

    def clean_github_url(self):
        url = self.cleaned_data.get('github_url', '')
        if url and constants.GITHUB_DOMAIN not in url:
            raise forms.ValidationError(f"Укажите ссылку на {constants.GITHUB_DOMAIN}")
        return url


def normalize_phone(raw_phone):
    """
    Приводит телефон к единому формату +7XXXXXXXXXX.
    Возвращает None, если формат неверный.
    """

    digits = ''.join(c for c in raw_phone if c.isdigit())
    if len(digits) != 11:
        return None
    if not (digits.startswith('7') or digits.startswith('8')):
        return None
    return f'+7{digits[1:]}'
