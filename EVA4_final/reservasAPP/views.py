from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Reserva
from .forms import ReservaForm


def index(request):
    return render(request, "index.html")


def reservas_listar(request):
    reservas = Reserva.objects.all().order_by("fecha_reserva", "hora")
    return render(request, "reservas/lista.html", {"reservas": reservas})


def reservas_crear(request):
    if request.method == "POST":
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Reserva creada correctamente.")
            return redirect("reservas_listar")
        messages.error(request, "Revisa los datos del formulario.")
    else:
        form = ReservaForm()

    return render(request, "reservas/crear.html", {"form": form})


def reservas_editar(request, pk):
    reserva = get_object_or_404(Reserva, pk=pk)

    if request.method == "POST":
        form = ReservaForm(request.POST, instance=reserva)
        if form.is_valid():
            form.save()
            messages.success(request, "Reserva actualizada correctamente.")
            return redirect("reservas_listar")
        messages.error(request, "Revisa los datos del formulario.")
    else:
        form = ReservaForm(instance=reserva)

    return render(request, "reservas/editar.html", {"form": form, "reserva": reserva})


def reservas_eliminar(request, pk):
    reserva = get_object_or_404(Reserva, pk=pk)

    if request.method == "POST":
        reserva.delete()
        messages.success(request, "Reserva eliminada correctamente.")
        return redirect("reservas_listar")

    return render(request, "reservas/eliminar.html", {"reserva": reserva})
