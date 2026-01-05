from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Project
from .serializers import ProjectSerializer


class ProjectListCreateAPIView(generics.ListCreateAPIView):
    """
    API View para listar e criar projetos.

    GET /api/projects/ - Lista todos os projetos
    POST /api/projects/ - Cria um novo projeto

    Requer autenticação JWT.
    """
    queryset = Project.objects.all().prefetch_related('collaborators', 'tasks')
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        """
        Salva o projeto ao criar.
        """
        serializer.save()


class ProjectDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API View para visualizar, editar ou deletar um projeto específico.

    GET /api/projects/<id>/ - Visualizar projeto
    PUT /api/projects/<id>/ - Atualizar projeto
    DELETE /api/projects/<id>/ - Deletar projeto

    Requer autenticação JWT.
    """
    queryset = Project.objects.all().prefetch_related('collaborators', 'tasks')
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]


class APIStatusView(APIView):
    """
    View simples para verificar se a API está funcionando.
    """
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response({
            'status': 'API funcionando!',
            'version': '1.0',
            'endpoints': {
                'projects': '/api/projects/',
                'token': '/api/token/',
                'token_refresh': '/api/token/refresh/',
            }
        })
