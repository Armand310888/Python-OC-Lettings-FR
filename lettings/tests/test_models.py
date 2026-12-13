"""Check address validation and the one-to-one relationship with a letting."""

import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError

from lettings.models import Address, Letting


def test_address_string_contains_number_and_street(address):
    """Display the street number followed by the street name."""
    assert str(address) == '42 Main Street'


def test_address_plural_is_addresses():
    """Use the correct English plural in Django admin."""
    assert Address._meta.verbose_name_plural == 'addresses'


@pytest.mark.parametrize('field, invalid_value', [
    ('number', 10000),
    ('zip_code', 100000),
    ('state', 'C'),
    ('state', 'CAL'),
    ('country_iso_code', 'US'),
    ('country_iso_code', 'USAA'),
])
def test_invalid_address_field(address, field, invalid_value):
    """Reject the given invalid value on the expected field."""
    # Change just the field named by this parameter set.
    setattr(address, field, invalid_value)

    with pytest.raises(ValidationError) as error:
        address.full_clean()

    errors_by_field = error.value.message_dict
    assert field in errors_by_field


def test_address_accepts_maximum_numbers(address):
    """Allow the upper limits for street numbers and ZIP codes."""
    address.number = 9999
    address.zip_code = 99999
    address.full_clean()


def test_letting_string_returns_title(letting):
    """Use the property title as the letting label."""
    assert str(letting) == 'California Holiday Home'


def test_letting_has_associated_address(letting, address):
    """Retrieve the same address through the saved letting."""
    saved_letting = Letting.objects.get(pk=letting.pk)

    assert saved_letting.address == address


def test_address_cannot_be_shared(letting):
    """Reject a second letting at an occupied address."""
    with pytest.raises(IntegrityError):
        Letting.objects.create(title='Another home', address=letting.address)


def test_deleting_address_deletes_letting(letting):
    """Remove the associated letting when its address is deleted."""
    letting.address.delete()

    remaining_lettings = Letting.objects.filter(pk=letting.pk)
    assert not remaining_lettings.exists()
