#!/bin/bash

# Build the Docker image
docker build -t kivy-android-builder .

# Run the container to build the APK
docker run --name kivy-builder kivy-android-builder

# Copy the APK from the container
docker cp kivy-builder:/app/bin ./bin_docker

# Clean up
docker rm kivy-builder

# Check if the APK was built
if [ -d bin_docker ]; then
    echo "APK build process completed. Check bin_docker directory for the APK."
    ls -la bin_docker/
else
    echo "APK build failed. Check the logs for errors."
fi