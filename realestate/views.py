from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import RealEstate, RealEstateImage
from .forms import RealEstateForm


def realestate_list_view(request):
    listings = RealEstate.objects.filter(is_active=True)
    return render(request, 'realestate/realestate_list.html', {'listings': listings})


@login_required
def my_realestate_view(request):
    listings = RealEstate.objects.filter(user=request.user)
    return render(request, 'realestate/my_realestate.html', {'listings': listings})


@login_required
def realestate_create_view(request):
    if request.method == 'POST':
        form = RealEstateForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.user = request.user
            listing.save()

            images = request.FILES.getlist('images')
            for i, image in enumerate(images):
                RealEstateImage.objects.create(
                    realestate=listing,
                    image=image,
                    is_primary=(i == 0 and not listing.image)
                )

            messages.success(request, 'Your real estate listing has been created!')
            return redirect('my_realestate')
    else:
        form = RealEstateForm()
    return render(request, 'realestate/realestate_form.html', {'form': form, 'action': 'Create'})


@login_required
def realestate_edit_view(request, pk):
    listing = get_object_or_404(RealEstate, pk=pk, user=request.user)
    if request.method == 'POST':
        form = RealEstateForm(request.POST, request.FILES, instance=listing)
        if form.is_valid():
            form.save()

            images = request.FILES.getlist('images')
            for image in images:
                RealEstateImage.objects.create(
                    realestate=listing,
                    image=image,
                    is_primary=False
                )

            delete_ids = request.POST.getlist('delete_images')
            if delete_ids:
                RealEstateImage.objects.filter(pk__in=delete_ids, realestate=listing).delete()

            messages.success(request, 'Your real estate listing has been updated!')
            return redirect('my_realestate')
    else:
        form = RealEstateForm(instance=listing)
    existing_images = listing.images.all()
    return render(request, 'realestate/realestate_form.html', {
        'form': form,
        'action': 'Edit',
        'existing_images': existing_images,
    })


@login_required
def realestate_delete_view(request, pk):
    listing = get_object_or_404(RealEstate, pk=pk, user=request.user)
    if request.method == 'POST':
        listing.delete()
        messages.success(request, 'Your real estate listing has been deleted.')
        return redirect('my_realestate')
    return render(request, 'realestate/realestate_confirm_delete.html', {'listing': listing})


def realestate_detail_view(request, pk):
    listing = get_object_or_404(RealEstate, pk=pk, is_active=True)
    all_images = []
    if listing.image:
        all_images.append({'url': listing.image.url, 'is_primary': True})
    for img in listing.images.all():
        all_images.append({'url': img.image.url, 'is_primary': False})
    return render(request, 'realestate/realestate_detail.html', {'listing': listing, 'all_images': all_images})
