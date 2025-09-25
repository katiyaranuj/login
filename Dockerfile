# Use an official Python base image
FROM python:3.11

# Install Tkinter (already included in many Python images)
RUN apt-get update && apt-get install -y python3-tk

# Set working directory inside the container
WORKDIR /app

# Copy project files to the container
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run the Tkinter application
CMD ["python", "app.py"]