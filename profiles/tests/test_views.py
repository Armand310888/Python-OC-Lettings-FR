"""Check the profile list and detail pages."""

import pytest
from django.urls import reverse
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_profiles_index(client, profile):
    """Show the saved profile and a link to its detail page."""
    url = reverse('profiles:index')

    response = client.get(url)

    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/index.html')

    displayed_profiles = list(response.context['profiles_list'])
    assert displayed_profiles == [profile]
    assertContains(response, profile.user.username)
    detail_link = f'href="/profiles/{profile.user.username}/"'
    assertContains(response, detail_link)


@pytest.mark.django_db
def test_empty_profiles_index(client):
    """Display the empty state when there are no profiles."""
    url = reverse('profiles:index')

    response = client.get(url)

    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/index.html')

    displayed_profiles = list(response.context['profiles_list'])
    assert displayed_profiles == []
    assertContains(response, 'No profiles are available.')


def test_profile_detail(client, profile):
    """Render the requested profile and its user details."""
    url = reverse('profiles:profile', kwargs={'username': profile.user.username})

    response = client.get(url)

    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/profile.html')
    assert response.context['profile'] == profile
    assertContains(response, profile.user.email)
    assertContains(response, profile.favorite_city)
