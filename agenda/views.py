from django.shortcuts import render, redirect, get_object_or_404
from .models import Contacto, Direccion, Telefono
from .forms import ContactoForm, DireccionForm, TelefonoForm


def inicio(request):
    return redirect('contactos_lista')


def contactos_lista(request):
    contactos = Contacto.objects.all()
    context = {
        'titulo': 'Agenda de contactos',
        'contactos': contactos
    }
    return render(request, 'contactos/lista.html', context)


def contacto_crear(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST, request.FILES)
        if form.is_valid():
            contacto = form.save()
            return redirect('contacto_editar', pk=contacto.id)
    else:
        form = ContactoForm()

    context = {
        'titulo': 'Agregar contacto',
        'form': form
    }
    return render(request, 'contactos/crear.html', context)


def contacto_editar(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    direccion = Direccion.objects.filter(contacto=contacto).first()
    telefonos = Telefono.objects.filter(contacto=contacto)

    contacto_form = ContactoForm(instance=contacto)
    contacto_form.fields['fecha_nacio'].input_formats = ['%Y-%m-%d']

    direccion_form = DireccionForm(instance=direccion)
    telefono_form = TelefonoForm()

    tab = request.GET.get('tab', 'contacto')
    agregar = request.GET.get('agregar', False)

    if request.method == 'POST':
        accion = request.POST.get('accion')

        if accion == 'guardar_contacto':
            contacto_form = ContactoForm(
                request.POST, request.FILES, instance=contacto
            )
            if contacto_form.is_valid():
                contacto_form.save()
            return redirect('{}?tab=contacto'.format(request.path))

        if accion == 'guardar_direccion':
            direccion_form = DireccionForm(request.POST, instance=direccion)
            if direccion_form.is_valid():
                direccion = direccion_form.save(commit=False)
                direccion.contacto = contacto
                direccion.save()
            return redirect('{}?tab=direccion'.format(request.path))

        if accion == 'guardar_telefonos':
            for telefono in telefonos:
                tipo = request.POST.get('tipo_{}'.format(telefono.id))
                alias = request.POST.get('alias_{}'.format(telefono.id))
                numero = request.POST.get('numero_{}'.format(telefono.id))
                if tipo and alias and numero:
                    telefono.tipo = tipo
                    telefono.alias = alias
                    telefono.numero = numero
                    telefono.save()

            telefono_form = TelefonoForm(request.POST)
            if telefono_form.is_valid():
                nuevo = telefono_form.save(commit=False)
                nuevo.contacto = contacto
                nuevo.save()

            return redirect('{}?tab=telefonos'.format(request.path))

    context = {
        'titulo': 'Editar contacto',
        'contacto': contacto,
        'contacto_form': contacto_form,
        'direccion_form': direccion_form,
        'telefono_form': telefono_form,
        'telefonos': telefonos,
        'tab': tab,
        'agregar': agregar,
    }
    return render(request, 'contactos/editar.html', context)


def contacto_eliminar(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    contacto.delete()
    return redirect('contactos_lista')


def telefono_eliminar(request, contacto_id, telefono_id):
    telefono = get_object_or_404(
        Telefono, pk=telefono_id, contacto_id=contacto_id
    )
    telefono.delete()
    return redirect('/contactos/{}/editar/?tab=telefonos'.format(contacto_id))