"""Verify the address and letting copy against the original database schema."""

from importlib import import_module

import pytest
from django.db import connection
from django.db.migrations.executor import MigrationExecutor

from lettings.models import Address, Letting


# SQLite needs transaction=True to change the test database schema.
@pytest.mark.django_db(transaction=True)
def test_copy_lettings_data():
    """Preserve every address field and link the letting to the original address ID."""
    # 1. Load the model definitions that existed just before the copy.
    before_copy = [
        ('oc_lettings_site', '0001_initial'),
        ('lettings', '0001_initial'),
    ]
    executor = MigrationExecutor(connection)
    historical_state = executor.loader.project_state(before_copy)
    historical_apps = historical_state.apps
    OldAddress = historical_apps.get_model('oc_lettings_site', 'Address')
    OldLetting = historical_apps.get_model('oc_lettings_site', 'Letting')

    # 2. The test database already has the new tables. Restore the old ones temporarily.
    with connection.schema_editor() as editor:
        editor.create_model(OldAddress)
        editor.create_model(OldLetting)

    try:
        # 3. Use distinct IDs to detect a broken link between the two rows.
        old_address = OldAddress.objects.create(
            id=17,
            number=42,
            street='Main Street',
            city='Los Angeles',
            state='CA',
            zip_code=90001,
            country_iso_code='USA',
        )
        old_letting = OldLetting.objects.create(
            id=83,
            title='Beach House',
            address=old_address,
        )

        # 4. A module name starting with a number requires a dynamic import.
        migration = import_module('lettings.migrations.0002_copy_lettings_data')
        with connection.schema_editor() as editor:
            migration.copy_lettings_data(historical_apps, editor)

        # 5. Check every copied field and follow the new relation.
        assert Address.objects.count() == 1
        assert Letting.objects.count() == 1

        new_address = Address.objects.get(id=old_address.id)
        assert new_address.number == old_address.number
        assert new_address.street == old_address.street
        assert new_address.city == old_address.city
        assert new_address.state == old_address.state
        assert new_address.zip_code == old_address.zip_code
        assert new_address.country_iso_code == old_address.country_iso_code

        new_letting = Letting.objects.get(id=old_letting.id)
        assert new_letting.title == old_letting.title
        assert new_letting.address_id == old_letting.address_id
        assert new_letting.address == new_address
    finally:
        # 6. Remove the dependent table first, even if a check failed.
        with connection.schema_editor() as editor:
            editor.delete_model(OldLetting)
            editor.delete_model(OldAddress)
