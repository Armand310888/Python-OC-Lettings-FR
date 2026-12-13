"""Check home page routing."""

from django.urls import resolve, reverse

from oc_lettings_site import views


def test_home_url():
    """Resolve the public root to the site index."""
    url = reverse('index')
    match = resolve(url)

    assert url == '/'
    assert match.func == views.index
