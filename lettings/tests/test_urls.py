"""Check named lettings routes and their view arguments."""

from django.urls import resolve, reverse

from lettings import views


def test_lettings_index_url():
    """Resolve the lettings list to its application index."""
    url = reverse('lettings:index')
    match = resolve(url)

    assert url == '/lettings/'
    assert match.func == views.index


def test_letting_detail_url():
    """Pass the letting_id from the URL to the detail view."""
    url = reverse('lettings:letting', kwargs={'letting_id': 42})
    match = resolve(url)

    assert url == '/lettings/42/'
    assert match.func == views.letting_detail
    assert match.kwargs == {'letting_id': 42}
