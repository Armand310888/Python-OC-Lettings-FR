"""Data models for profiles."""

from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Store a user's favorite city."""

    # Keep user.profile on the original model until it is retired.
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='+')
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        """Return the username associated with this profile."""
        return self.user.username
