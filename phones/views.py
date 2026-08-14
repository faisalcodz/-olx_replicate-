from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Phone, PhoneImage
from .forms import PhoneForm


def phone_list_view(request):
    phones = Phone.objects.filter(is_active=True)
    return render(request, 'phones/phone_list.html', {'phones': phones})


@login_required
def my_phones_view(request):
    phones = Phone.objects.filter(user=request.user)
    return render(request, 'phones/my_phones.html', {'phones': phones})


@login_required
def phone_create_view(request):
    if request.method == 'POST':
        form = PhoneForm(request.POST, request.FILES)
        if form.is_valid():
            phone = form.save(commit=False)
            phone.user = request.user
            phone.save()

            # Handle multiple image uploads
            images = request.FILES.getlist('images')
            for i, image in enumerate(images):
                PhoneImage.objects.create(
                    phone=phone,
                    image=image,
                    is_primary=(i == 0 and not phone.image)
                )

            messages.success(request, 'Your phone listing has been created!')
            return redirect('my_phones')
    else:
        form = PhoneForm()
    return render(request, 'phones/phone_form.html', {'form': form, 'action': 'Create'})


@login_required
def phone_edit_view(request, pk):
    phone = get_object_or_404(Phone, pk=pk, user=request.user)
    if request.method == 'POST':
        form = PhoneForm(request.POST, request.FILES, instance=phone)
        if form.is_valid():
            form.save()

            # Handle new multiple image uploads
            images = request.FILES.getlist('images')
            for image in images:
                PhoneImage.objects.create(
                    phone=phone,
                    image=image,
                    is_primary=False
                )

            # Handle image deletions
            delete_ids = request.POST.getlist('delete_images')
            if delete_ids:
                PhoneImage.objects.filter(pk__in=delete_ids, phone=phone).delete()

            messages.success(request, 'Your phone listing has been updated!')
            return redirect('my_phones')
    else:
        form = PhoneForm(instance=phone)
    existing_images = phone.images.all()
    return render(request, 'phones/phone_form.html', {
        'form': form,
        'action': 'Edit',
        'existing_images': existing_images,
    })


@login_required
def phone_delete_view(request, pk):
    phone = get_object_or_404(Phone, pk=pk, user=request.user)
    if request.method == 'POST':
        phone.delete()
        messages.success(request, 'Your phone listing has been deleted.')
        return redirect('my_phones')
    return render(request, 'phones/phone_confirm_delete.html', {'phone': phone})


def phone_detail_view(request, pk):
    phone = get_object_or_404(Phone, pk=pk, is_active=True)
    all_images = []
    if phone.image:
        all_images.append({'url': phone.image.url, 'is_primary': True})
    for img in phone.images.all():
        all_images.append({'url': img.image.url, 'is_primary': False})
    return render(request, 'phones/phone_detail.html', {'phone': phone, 'all_images': all_images})
