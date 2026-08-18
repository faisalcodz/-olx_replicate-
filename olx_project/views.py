from django.shortcuts import render
from django.db.models import Q
from cars.models import Car
from phones.models import Phone
from realestate.models import RealEstate


def home_view(request):
    return render(request, 'home.html')


def search_view(request):
    query = request.GET.get('q', '').strip()
    cars = Car.objects.none()
    phones = Phone.objects.none()
    properties = RealEstate.objects.none()

    if query:
        cars = Car.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(make__icontains=query) |
            Q(model_name__icontains=query) |
            Q(location__icontains=query) |
            Q(category__icontains=query),
            is_active=True
        )
        phones = Phone.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(brand__icontains=query) |
            Q(model_name__icontains=query) |
            Q(location__icontains=query),
            is_active=True
        )
        properties = RealEstate.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(property_type__icontains=query) |
            Q(location__icontains=query),
            is_active=True
        )

    total_results = cars.count() + phones.count() + properties.count()

    context = {
        'query': query,
        'cars': cars,
        'phones': phones,
        'properties': properties,
        'total_results': total_results,
    }
    return render(request, 'search_results.html', context)
