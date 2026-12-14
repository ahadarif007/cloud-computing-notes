FROM python:3.9-slim

# Install development tools
RUN apt-get update && apt-get install -y \
    git \
    vim \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /workspace

# Install Python packages
RUN pip install --no-cache-dir \
    flask \
    requests \
    pytest \
    black \
    pylint

# Default command
CMD ["bash"]