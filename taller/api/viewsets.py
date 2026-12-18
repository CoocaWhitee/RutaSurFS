from django.db.models import ProtectedError
from rest_framework import status, viewsets
from rest_framework.response import Response

from taller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
from taller.api.serializers import (
    ClienteSerializer,
    CategoriaServicioSerializer,
    VehiculoSerializer,
    OrdenTrabajoSerializer,
)


class TallerViewSet(viewsets.ModelViewSet):
    def destroy(self, request, *args, **kwargs):
        objeto = self.get_object()
        try:
            objeto.delete()
        except ProtectedError:
            return Response(
                {"error": "No se puede eliminar: tiene órdenes de trabajo asociadas."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response({"mensaje": "Eliminado correctamente."}, status=status.HTTP_200_OK)


class ClienteViewSet(TallerViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class CategoriaServicioViewSet(TallerViewSet):
    queryset = CategoriaServicio.objects.all()
    serializer_class = CategoriaServicioSerializer

    def get_queryset(self):
        queryset = CategoriaServicio.objects.all()
        activa = self.request.query_params.get("activa")
        if activa == "true":
            queryset = queryset.filter(activa=True)
        elif activa == "false":
            queryset = queryset.filter(activa=False)
        return queryset


class VehiculoViewSet(TallerViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer


class OrdenTrabajoViewSet(TallerViewSet):
    queryset = OrdenTrabajo.objects.all()
    serializer_class = OrdenTrabajoSerializer
