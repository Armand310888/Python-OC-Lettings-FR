"""Verify the profile copy against the original database schema."""

from importlib import import_module

import pytest
from django.contrib.auth.models import User
from django.db import connection
from django.db.migrations.executor import MigrationExecutor

from profiles.models import Profile


# SQLite needs transaction=True to change the test database schema.
@pytest.mark.django_db(transaction=True)
def test_copy_profiles_data(user):
    """Preserve profile IDs, user links and both filled and blank favorite cities."""
    # 1. Load the model definitions that existed just before the copy.
    before_copy = [
        ('oc_lettings_site', '0001_initial'),
        ('profiles', '0001_initial'),
    ]
    executor = MigrationExecutor(connection)
    historical_state = executor.loader.project_state(before_copy)
    historical_apps = historical_state.apps
    OldProfile = historical_apps.get_model('oc_lettings_site', 'Profile')

    # 2. Restore the source table temporarily in the test database.
    with connection.schema_editor() as editor:
        editor.create_model(OldProfile)

    try:
        # 3. The user fixture provides Alex. Sam has no favorite city.
        sam = User.objects.create_user(username='sam')
        old_alex_profile = OldProfile.objects.create(
            id=31,
            user_id=user.id,
            favorite_city='Seattle',
        )
        old_sam_profile = OldProfile.objects.create(
            id=57,
            user_id=sam.id,
            favorite_city='',
        )

        # 4. Import the numbered migration and run its actual copy function.
        migration = import_module('profiles.migrations.0002_copy_profiles_data')
        with connection.schema_editor() as editor:
            migration.copy_profiles_data(historical_apps, editor)

        # 5. Check that each profile kept its ID, user and favorite city.
        assert Profile.objects.count() == 2

        new_alex_profile = Profile.objects.get(id=old_alex_profile.id)
        assert new_alex_profile.user == user
        assert new_alex_profile.favorite_city == old_alex_profile.favorite_city

        new_sam_profile = Profile.objects.get(id=old_sam_profile.id)
        assert new_sam_profile.user == sam
        assert new_sam_profile.favorite_city == old_sam_profile.favorite_city
    finally:
        # 6. Remove the temporary table even if a check failed.
        with connection.schema_editor() as editor:
            editor.delete_model(OldProfile)
