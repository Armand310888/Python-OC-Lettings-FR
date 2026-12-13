"""Check the default Django error handlers with debug mode disabled."""

from unittest.mock import patch

from django.urls import reverse
from pytest_django.asserts import assertContains, assertNotContains, assertTemplateUsed


def test_unknown_url_returns_custom_404(client, settings):
    """Show the custom 404 page and a link home for an unknown URL."""
    settings.DEBUG = False

    response = client.get('/unknown-page/')

    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')
    assertContains(response, 'Page not found', status_code=404)
    assertContains(response, 'href="/">Back to home', status_code=404)


def test_server_error_returns_custom_500(client, settings):
    """Show the custom 500 page without leaking the exception message."""
    settings.DEBUG = False
    # Inspect the HTTP response instead of raising the simulated error in pytest.
    client.raise_request_exception = False

    home_url = reverse('index')
    simulated_error = RuntimeError('Internal detail')

    # Only the home view fails. Django can still render the real 500 page.
    with patch('oc_lettings_site.views.render', side_effect=simulated_error):
        response = client.get(home_url)

    assert response.status_code == 500
    assertTemplateUsed(response, '500.html')
    assertContains(response, 'Something went wrong', status_code=500)
    assertContains(response, 'href="/">Back to home', status_code=500)
    assertNotContains(response, 'Internal detail', status_code=500)
