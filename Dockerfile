# Small official Python base image
FROM python:3.12-slim

# Folder inside the container
WORKDIR /app

# Install dependencies first so Docker can cache this step
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application
COPY app.py .

# Run as a normal user, not root
RUN useradd --create-home appuser
USER appuser

# Document the app's port
EXPOSE 5000

# Start with a production server
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
