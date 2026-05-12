from django.db import migrations
from django.contrib.auth.hashers import make_password


def create_test_data(apps, schema_editor):
    User = apps.get_model('users', 'User')
    Project = apps.get_model('projects', 'Project')
    Skill = apps.get_model('projects', 'Skill')

    password = make_password('testpass123')

    u1 = User.objects.create(
        email='ivan@test.ru',
        name='Иван',
        surname='Петров',
        phone='+79991111111',
        password=password,
        is_active=True,
    )

    u2 = User.objects.create(
        email='maria@test.ru',
        name='Мария',
        surname='Смирнова',
        phone='+79992222222',
        password=password,
        is_active=True,
    )
    # Навыки
    s1 = Skill.objects.create(name='Python')
    s2 = Skill.objects.create(name='Django')
    s3 = Skill.objects.create(name='PostgreSQL')
    s4 = Skill.objects.create(name='JavaScript')

    # Проекты
    p1 = Project.objects.create(
        name='Веб-приложение на Django',
        description='Разработка веб-приложения для поиска команды.',
        owner=u1,
        github_url='https://github.com/',
        status='open'
    )
    p1.skills.add(s1, s2, s3)
    p1.participants.add(u2)

    p2 = Project.objects.create(
        name='Дашборд аналитики',
        description='Визуализация данных на Python.',
        owner=u2,
        status='open'
    )
    p2.skills.add(s1, s3)


class Migration(migrations.Migration):
    dependencies = [
        ('projects', '0001_initial'),
        ('users', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_test_data),
    ]
