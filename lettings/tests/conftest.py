"""Sample addresses and lettings for database tests."""

import pytest

from lettings.models import Address, Letting


# The db fixture enables test database access and isolates each test.
@pytest.fixture
def address(db):
    """Return a saved address in the isolated test database."""
    address = Address.objects.create(
        number=42,
        street='Main Street',
        city='Los Angeles',
        state='CA',
        zip_code=90001,
        country_iso_code='USA',
    )
    return address


@pytest.fixture
def letting(address):
    """Return a rental property linked to the sample address."""
    return Letting.objects.create(title='California Holiday Home', address=address)
