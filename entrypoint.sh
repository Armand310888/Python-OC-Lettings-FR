# Stop the script if a command fails
set -e

# Define the initial database bundled with the Docker image
INITIAL_DB="/app/oc-lettings-site.sqlite3"

# Tell Django to use the database stored in /app/data
export SQLITE_PATH="/app/data/oc-lettings-site.sqlite3"

# Create the database directory if it does not exist
mkdir -p /app/data

# Check whether the database used by Django already exists
if [ ! -f "$SQLITE_PATH" ]; then

    # Require a new administrator password on first initialization
    if [ -z "$DJANGO_SUPERUSER_PASSWORD" ]; then
        echo "Error: DJANGO_SUPERUSER_PASSWORD is required."
        exit 1
    fi

    # Copy the initial database to a temporary file before securing it
    cp "$INITIAL_DB" /app/data/initializing.sqlite3

    # Update the administrator password and remove existing sessions
    SQLITE_PATH=/app/data/initializing.sqlite3 python manage.py shell <<'PYTHON'
import os
from django.contrib.auth.models import User
from django.contrib.sessions.models import Session

admin = User.objects.get(is_superuser=True)
admin.set_password(os.environ['DJANGO_SUPERUSER_PASSWORD'])
admin.save()

Session.objects.all().delete()
PYTHON

    # Use the new database only after initialization succeeds
    mv /app/data/initializing.sqlite3 "$SQLITE_PATH"
fi

# Apply pending migrations on every container start
python manage.py migrate --noinput

# Replace the shell with the command supplied by Docker (Gunicorn by default)
exec "$@"
