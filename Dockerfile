# Use a lightweight Python base image
FROM python:3.12-slim

# Display Python logs immediately
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy the dependency list into the image
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code and initial SQLite database
# First dot: build context root. Second dot: current working directory (/app).
COPY . .

# Collect static files using a temporary, non-secret build key
# --noinput prevents interactive prompts during automated builds
RUN SECRET_KEY=build-only-key python manage.py collectstatic --noinput

# Document the port used by Gunicorn inside the container
# Port 8000 is a common convention for Django applications
# EXPOSE does not publish the port. Use docker run -p to publish it.
EXPOSE 8000

# Run the initialization script when the container starts
ENTRYPOINT ["sh", "/app/entrypoint.sh"]

# Start Gunicorn and listen on port 8000 on all network interfaces
# --bind sets the listening address and port (all interfaces, port 8000)
# oc_lettings_site.wsgi:application specifies Django's WSGI entry point
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "oc_lettings_site.wsgi:application"]