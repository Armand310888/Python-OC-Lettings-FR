"""Route the home page, administration, lettings and profiles."""

from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('lettings/', include('lettings.urls')),
    path('profiles/', include('profiles.urls')),
    path('admin/', admin.site.urls),
]


if settings.DEBUG:
    def trigger_sentry_error(request):
        """Trigger an intentional exception to verify Sentry integration."""
        raise ZeroDivisionError("Sentry integration test")

    urlpatterns.append(
        path('sentry-debug/', trigger_sentry_error, name='sentry_debug')
    )
