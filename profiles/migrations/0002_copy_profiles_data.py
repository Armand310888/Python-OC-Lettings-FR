"""Copy existing profiles into the profiles application."""

from django.db import migrations


def copy_profiles_data(apps, schema_editor):
    """Copy profiles while retaining their IDs and existing user links.

    Args:
        apps: Registry of historical models at this migration step.
        schema_editor: Django schema editor for the active database.

    Returns:
        None: Rows are inserted into the new tables on that database.
    """
    database = schema_editor.connection.alias
    OldProfile = apps.get_model('oc_lettings_site', 'Profile')
    NewProfile = apps.get_model('profiles', 'Profile')

    for profile in OldProfile.objects.using(database).all():
        NewProfile.objects.using(database).create(
            id=profile.id,
            user_id=profile.user_id,
            favorite_city=profile.favorite_city,
        )


class Migration(migrations.Migration):
    """Copy profiles after both profile tables exist."""

    dependencies = [
        ('oc_lettings_site', '0001_initial'),
        ('profiles', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(copy_profiles_data),
    ]
