import io
import random
import uuid


from django.core.files.base import ContentFile
from django.urls import reverse
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin

from PIL import Image, ImageDraw, ImageFont

from users.manager import UserManager

from team_finder import constants


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=constants.MAX_LENGTH_NAME)
    surname = models.CharField(max_length=constants.MAX_LENGTH_SURNAME)
    phone = models.CharField(
        max_length=constants.MAX_LENGTH_PHONE,
        unique=True
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    github_url = models.URLField(blank=True)
    about = models.TextField(
        max_length=constants.MAX_LENGTH_ABOUT,
        blank=True
    )
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'surname', 'phone']

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return f"{self.name} {self.surname}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        if is_new and not self.avatar:
            self.avatar = self.create_default_avatar()
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("users:user_detail", kwargs={"user_id": self.pk})

    def create_default_avatar(self):
        """Создаёт аватар с буквой пользователя."""
        palette = [
            (52, 152, 219),
            (46, 204, 113),
            (52, 73, 94),
            (243, 156, 18),
            (211, 84, 0),
            (142, 68, 173),
            (26, 188, 156),
            (41, 128, 185)
        ]

        size = constants.AVATAR_SIZE
        img = Image.new('RGB', size, color=random.choice(palette))
        draw = ImageDraw.Draw(img)

        letter = self.name[0].upper() if self.name else 'U'

        try:
            font = ImageFont.truetype(
                constants.AVATAR_FONT_NAME,
                constants.AVATAR_FONT_SIZE
            )
        except Exception:
            font = ImageFont.load_default()

        try:
            left, top, right, bottom = draw.textbbox(
                (0, 0), letter, font=font
            )
            w, h = right - left, bottom - top
        except AttributeError:
            w, h = draw.textsize(letter, font=font)

        x = (size[0] - w) / 2
        y = (size[1] - h) / 2 - constants.AVATAR_ANCHOR_OFFSET

        draw.text((x, y), letter, fill=constants.AVATAR_TEXT_COLOR, font=font)

        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        return ContentFile(buffer.getvalue(), name=f'{uuid.uuid4()}.png')
