from django.urls import path
from . import views, api_views

app_name = 'core'

urlpatterns = [
    # URLs para páginas web
    path('', views.home, name='home'),
    path(
        'project/<int:project_id>/',
        views.project_detail,
        name='project_detail'
    ),
    path('tasks/', views.task_list, name='task_list'),

    # URLs da API REST
    path('api/', api_views.APIStatusView.as_view(), name='api_status'),
    path(
        'api/projects/',
        api_views.ProjectListCreateAPIView.as_view(),
        name='api_project_list'
    ),
    path(
        'api/projects/<int:pk>/',
        api_views.ProjectDetailAPIView.as_view(),
        name='api_project_detail'
    ),
]
