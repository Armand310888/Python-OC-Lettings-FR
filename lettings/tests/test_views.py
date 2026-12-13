"""Check the letting list and detail pages."""

import pytest
from django.urls import reverse
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_lettings_index(client, letting):
    """Show the saved letting and a link to its detail page."""
    url = reverse('lettings:index')

    response = client.get(url)

    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/index.html')

    displayed_lettings = list(response.context['lettings_list'])
    assert displayed_lettings == [letting]
    assertContains(response, letting.title)
    detail_link = f'href="/lettings/{letting.pk}/"'
    assertContains(response, detail_link)


@pytest.mark.django_db
def test_empty_lettings_index(client):
    """Display the empty state when there are no lettings."""
    url = reverse('lettings:index')

    response = client.get(url)

    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/index.html')

    displayed_lettings = list(response.context['lettings_list'])
    assert displayed_lettings == []
    assertContains(response, 'No lettings are available.')


def test_letting_detail(client, letting):
    """Render the requested letting and its address."""
    url = reverse('lettings:letting', kwargs={'letting_id': letting.pk})

    response = client.get(url)

    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/letting.html')
    assert response.context['title'] == letting.title
    assert response.context['address'] == letting.address
    assertContains(response, letting.title)
    assertContains(response, '42 Main Street')


@pytest.mark.django_db
def test_missing_letting_returns_404(client, settings):
    """Show the custom 404 page for a missing letting."""
    settings.DEBUG = False
    url = reverse('lettings:letting', kwargs={'letting_id': 9999})

    response = client.get(url)

    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')
