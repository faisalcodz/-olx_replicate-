from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Car, CarImage
from .forms import CarForm


def car_list_view(request):
    cars = Car.objects.filter(is_active=True)
    return render(request, 'cars/car_list.html', {'cars': cars})


@login_required
def my_cars_view(request):
    cars = Car.objects.filter(user=request.user)
    return render(request, 'cars/my_cars.html', {'cars': cars})


@login_required
def car_create_view(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            car = form.save(commit=False)
            car.user = request.user
            car.save()

            # Handle multiple image uploads
            images = request.FILES.getlist('images')
            for i, image in enumerate(images):
                CarImage.objects.create(
                    car=car,
                    image=image,
                    is_primary=(i == 0 and not car.image)
                )

            messages.success(request, 'Your car listing has been created!')
            return redirect('my_cars')
    else:
        form = CarForm()
    return render(request, 'cars/car_form.html', {'form': form, 'action': 'Create'})


@login_required
def car_edit_view(request, pk):
    car = get_object_or_404(Car, pk=pk, user=request.user)
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()

            # Handle new multiple image uploads
            images = request.FILES.getlist('images')
            for image in images:
                CarImage.objects.create(
                    car=car,
                    image=image,
                    is_primary=False
                )

            # Handle image deletions
            delete_ids = request.POST.getlist('delete_images')
            if delete_ids:
                CarImage.objects.filter(pk__in=delete_ids, car=car).delete()

            messages.success(request, 'Your car listing has been updated!')
            return redirect('my_cars')
    else:
        form = CarForm(instance=car)
    existing_images = car.images.all()
    return render(request, 'cars/car_form.html', {
        'form': form,
        'action': 'Edit',
        'existing_images': existing_images,
    })


@login_required
def car_delete_view(request, pk):
    car = get_object_or_404(Car, pk=pk, user=request.user)
    if request.method == 'POST':
        car.delete()
        messages.success(request, 'Your car listing has been deleted.')
        return redirect('my_cars')
    return render(request, 'cars/car_confirm_delete.html', {'car': car})


def car_detail_view(request, pk):
    car = get_object_or_404(Car, pk=pk, is_active=True)
    all_images = []
    if car.image:
        all_images.append({'url': car.image.url, 'is_primary': True})
    for img in car.images.all():
        all_images.append({'url': img.image.url, 'is_primary': False})
    return render(request, 'cars/car_detail.html', {'car': car, 'all_images': all_images})
