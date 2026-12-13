"""Check named profiles routes and their view arguments."""

from django.urls import resolve, reverse

from profiles import views


def test_profiles_index_url():
    """Resolve the profiles list to its application index."""
    url = reverse('profiles:index')
    match = resolve(url)

    assert url == '/profiles/'
    assert match.func == views.index


def test_profile_detail_url():
    """Pass the username from the URL to the detail view."""
    url = reverse('profiles:profile', kwargs={'username': 'alex'})
    match = resolve(url)

    assert url == '/profiles/alex/'
    assert match.func == views.profile_detail
    assert match.kwargs == {'username': 'alex'}
