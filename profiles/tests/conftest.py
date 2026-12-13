"""Sample users and profiles for database tests."""

import pytest
from django.contrib.auth.models import User

from profiles.models import Profile


# The db fixture enables test database access and isolates each test.
@pytest.fixture
def user(db):
    """Return a saved user without a profile or usable password."""
    user = User.objects.create_user(
        username='alex',
        first_name='Alex',
        last_name='Lee',
        email='alex@example.com',
    )
    return user


@pytest.fixture
def profile(user):
    """Return a saved profile linked to the sample user."""
    return Profile.objects.create(user=user, favorite_city='Seattle')
