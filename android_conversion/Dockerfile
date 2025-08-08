FROM ubuntu:20.04

ENV DEBIAN_FRONTEND=noninteractive

# Install dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    build-essential \
    git \
    wget \
    unzip \
    openjdk-8-jdk \
    autoconf \
    libtool \
    pkg-config \
    zlib1g-dev \
    libncurses5-dev \
    libncursesw5-dev \
    libtinfo5 \
    cmake \
    libffi-dev \
    libssl-dev

# Install buildozer and its dependencies
RUN pip3 install --upgrade pip
RUN pip3 install buildozer cython kivy

# Set up working directory
WORKDIR /app

# Copy the application files
COPY simple_main.py /app/main.py
COPY minimal_buildozer.spec /app/buildozer.spec

# Build the APK
CMD buildozer -v android debug