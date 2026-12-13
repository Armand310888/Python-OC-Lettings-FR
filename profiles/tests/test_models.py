"""Check profile labels, optional fields and user relationships."""

import pytest
from django.db import IntegrityError

from profiles.models import Profile


def test_profile_string_returns_username(profile):
    """Use the username as the profile label."""
    assert str(profile) == 'alex'


def test_profile_has_associated_user(profile, user):
    """Retrieve the linked user through the saved profile."""
    saved_profile = Profile.objects.get(pk=profile.pk)

    assert saved_profile.user == user


def test_user_can_access_profile(user, profile):
    """Retrieve the new profile through the reverse relation."""
    # Clear the cached relationship before reading it from the database.
    user.refresh_from_db()
    assert user.profile == profile


def test_favorite_city_is_optional(user):
    """Allow a profile to be saved without a favorite city."""
    profile = Profile(user=user)
    profile.full_clean()
    profile.save()

    saved_profile = Profile.objects.get(pk=profile.pk)

    assert saved_profile.favorite_city == ''


def test_user_cannot_have_two_profiles(profile):
    """Reject a second profile for the same user."""
    with pytest.raises(IntegrityError):
        Profile.objects.create(user=profile.user)


def test_deleting_user_deletes_profile(user, profile):
    """Remove the associated profile when its user is deleted."""
    user.delete()

    remaining_profiles = Profile.objects.filter(pk=profile.pk)
    assert not remaining_profiles.exists()
