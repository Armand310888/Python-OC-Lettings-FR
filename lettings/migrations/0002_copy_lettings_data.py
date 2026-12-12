"""Copy existing addresses and lettings into the new application."""

from django.db import migrations


def copy_lettings_data(apps, schema_editor):
    """Preserve primary keys and address links by copying addresses first."""
    database = schema_editor.connection.alias

    OldAddress = apps.get_model('oc_lettings_site', 'Address')
    NewAddress = apps.get_model('lettings', 'Address')
    OldLetting = apps.get_model('oc_lettings_site', 'Letting')
    NewLetting = apps.get_model('lettings', 'Letting')

    for address in OldAddress.objects.using(database).all():
        NewAddress.objects.using(database).create(
            id=address.id,
            number=address.number,
            street=address.street,
            city=address.city,
            state=address.state,
            zip_code=address.zip_code,
            country_iso_code=address.country_iso_code,
        )

    for letting in OldLetting.objects.using(database).all():
        NewLetting.objects.using(database).create(
            id=letting.id,
            title=letting.title,
            address_id=letting.address_id,
        )


class Migration(migrations.Migration):
    """Run the copy after both applications' tables exist."""

    dependencies = [
        ('oc_lettings_site', '0001_initial'),
        ('lettings', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(copy_lettings_data),
    ]
