from rest_framework import serializers
from .models import Project
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer para o modelo User (colaboradores).
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']


class ProjectSerializer(serializers.ModelSerializer):
    """
    Serializer para o modelo Project.
    Usado para listar e criar projetos via API REST.
    """
    # Mostrar informações dos colaboradores
    collaborators = UserSerializer(many=True, read_only=True)

    # IDs dos colaboradores para criação/edição
    collaborator_ids = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        many=True,
        write_only=True,
        required=False,
        source='collaborators'
    )

    # Campo calculado: número de tarefas
    tasks_count = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id',
            'name',
            'description',
            'status',
            'start_date',
            'end_date',
            'collaborators',
            'collaborator_ids',
            'tasks_count',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def get_tasks_count(self, obj):
        """
        Retorna o número de tarefas associadas ao projeto.
        """
        return obj.tasks.count()
