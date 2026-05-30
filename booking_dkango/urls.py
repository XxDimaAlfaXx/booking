
from django.contrib import admin
from django.urls import include, path

from booking  import views
from . import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include('booking.urls')),
]


if settings.DEBUG:
    from django.conf import settings
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)