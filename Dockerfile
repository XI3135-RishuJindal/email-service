# Dockerfile for Email Provider Integration Service

# Start with a base Python image
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy the requirements file into the image
COPY requirements.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY ./src ./src

# Expose the desired port for the application
EXPOSE 8000

# Define environment variable for the entry point
ENV PYTHONPATH=${PYTHONPATH}:/app/src

# Run the application
CMD ["python", "-m", "src.main"]