"""Check the home page and its navigation links."""

from django.urls import reverse
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_home_page(client):
    """Render the home page with links to both lists."""
    url = reverse('index')

    response = client.get(url)

    assert response.status_code == 200
    assertTemplateUsed(response, 'index.html')
    assertContains(response, 'Welcome to Holiday Homes')
    assertContains(response, 'href="/lettings/"')
    assertContains(response, 'href="/profiles/"')
