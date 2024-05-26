# Use an official NVIDIA CUDA runtime as a parent image
FROM nvidia/cuda:11.2.2-cudnn8-runtime-ubuntu20.04

# Set environment variables to prevent interactive prompts during package installations
ENV DEBIAN_FRONTEND=noninteractive

# Set the working directory
WORKDIR /app

# Copy requirements.txt into the container
COPY requirements.txt /app/requirements.txt

# Update the package list, upgrade existing packages, and install necessary packages
RUN apt-get update && apt-get upgrade -y && \
    apt-get install -y git python3 python3-pip && \
    rm -rf /var/lib/apt/lists/*

# Create a symbolic link for python to point to python3
RUN ln -s /usr/bin/python3 /usr/bin/python

# Install Python dependencies
RUN python3 -m pip install --upgrade pip
RUN python3 -m pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . /app

# Expose the port on which the Django app will run
EXPOSE 8001

CMD ["python3", "./model_server.py"]
