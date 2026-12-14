FROM nginx:alpine

# Copy a requirements file first (if we had one)
# This layer would only rebuild if requirements change

# Copy application code last
# This layer rebuilds whenever code changes
COPY index.html /usr/share/nginx/html/

EXPOSE 80