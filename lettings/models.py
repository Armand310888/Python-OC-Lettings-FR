"""Data models for lettings."""

from django.core.validators import MaxValueValidator, MinLengthValidator
from django.db import models


class Address(models.Model):
    """Store a postal address that can belong to at most one letting."""

    number = models.PositiveIntegerField(validators=[MaxValueValidator(9999)])
    street = models.CharField(max_length=64)
    city = models.CharField(max_length=64)
    state = models.CharField(max_length=2, validators=[MinLengthValidator(2)])
    zip_code = models.PositiveIntegerField(validators=[MaxValueValidator(99999)])
    country_iso_code = models.CharField(max_length=3, validators=[MinLengthValidator(3)])

    class Meta:
        """Set the plural label used in the administration interface."""

        verbose_name_plural = 'addresses'

    def __str__(self):
        """Return the house number and street as a single string."""
        return f'{self.number} {self.street}'


class Letting(models.Model):
    """Represent a rental property with a title and a unique address."""

    title = models.CharField(max_length=256)
    address = models.OneToOneField(Address, on_delete=models.CASCADE)

    def __str__(self):
        """Return the letting title as its display name."""
        return self.title
