FROM nginx:alpine

ARG APP_VERSION=1.0
ENV VERSION=${APP_VERSION}

COPY index.html /usr/share/nginx/html/

RUN echo "<p>App Version: ${VERSION}</p>" >> /usr/share/nginx/html/index.html

EXPOSE 80