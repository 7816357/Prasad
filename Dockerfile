# Use the official Python image.
# https://hub.docker.com/_/python
FROM python:3.11-slim

# Allow statements and log messages to immediately appear in the Knative logs
ENV PYTHONUNBUFFERED True

# Set the working directory in the container
WORKDIR /app

# Copy the dependencies file to the working directory
COPY requirements.txt .

# Install dependencies
# We use the --no-cache-dir flag to keep the image small
RUN pip install --no-cache-dir -r requirements.txt

# Copy the content of the local src directory to the working directory
COPY . .

# Initialize the database
RUN python init_db.py

# Run the web service on container startup.
# We use gunicorn as the production WSGI server.
# Number of workers should be adjusted based on the server's resources.
# For CPU-bound tasks like image processing, you might want more workers or threads.
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 run:app
