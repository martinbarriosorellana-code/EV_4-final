from django.urls import path
from . import views
from . import api_views

urlpatterns = [

    path("", views.index, name="index"),
    path("reservas/", views.reservas_listar, name="reservas_listar"),
    path("reservas/crear/", views.reservas_crear, name="reservas_crear"),
    path("reservas/<int:pk>/editar/", views.reservas_editar, name="reservas_editar"),
    path("reservas/<int:pk>/eliminar/", views.reservas_eliminar, name="reservas_eliminar"),

    # API
    path("api/reservas/", api_views.reservas_list_create, name="api_reservas_list_create"),
    path("api/reservas/<int:pk>/", api_views.reservas_detail, name="api_reservas_detail"),
]
