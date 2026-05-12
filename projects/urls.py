from . import views

from django.urls import path

app_name = 'projects'


urlpatterns = [
    path('list/', views.project_list, name='project_list'),
    path('<int:project_id>/', views.project_detail, name='project_detail'),
    path('create-project/', views.project_create, name='project_create'),
    path('<int:project_id>/edit/', views.project_edit, name='project_edit'),

    path('<int:project_id>/complete/', views.project_complete, name='project_complete'),
    path('<int:project_id>/toggle-participate/',
         views.toggle_participate, name='toggle_participate'),

    path('skills/', views.skill_autocomplete, name='skill_autocomplete'),
    path('<int:project_id>/skills/add/', views.add_skill, name='add_skill'),
    path('<int:project_id>/skills/<int:skill_id>/remove/', views.remove_skill, name='remove_skill'),
]
