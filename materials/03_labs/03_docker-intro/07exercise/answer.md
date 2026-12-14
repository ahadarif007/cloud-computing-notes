- ARG is a build-time variable. It is available only while building the Docker image.
- ENV is an environment variable available both during the build and when the container runs.
- Available at runtime: ENV
- ARG used when we need to customise the image during the build, such as a version or build configuration.
- Use ENV when the application needs configuration while the container is running, such as environment-specific
  settings.
- In this exercise, APP_VERSION is passed through ARG during the build and then stored in ENV as VERSION.