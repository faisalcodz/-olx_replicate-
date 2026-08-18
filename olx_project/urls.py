from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import home_view, search_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('search/', search_view, name='search'),
    path('accounts/', include('accounts.urls')),
    path('accounts/', include('allauth.urls')),
    path('cars/', include('cars.urls')),
    path('phones/', include('phones.urls')),
    path('realestate/', include('realestate.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)