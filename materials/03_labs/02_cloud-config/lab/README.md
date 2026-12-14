<img src="./atuLogo2.jpg" height="200" align="centre"/>

# ATU Cloud Native Computing

# Lab: Configuration for Cloud Native Applications

## Lab Objectives

In this lab you'll:

- Create custom configuration properties in Spring Boot
- Use Spring profiles to manage environment-specific configuration
- Externalize configuration using command-line arguments, JVM properties, and environment variables
- Build a centralized configuration server using Spring Cloud Config
- Implement configuration refresh without application restart

## Introduction

Configuration management is critical in cloud-native applications. Instead of hardcoding values or maintaining separate builds for different environments, cloud-native apps use externalized configuration that can be changed independently of the application code.
In this lab, you'll explore Spring Boot's configuration capabilities, starting with internal configuration (packaged with the application) and progressing to external configuration served by a dedicated config server. This approach aligns with the 15-factor app methodology and enables the same build artifact to run in multiple environments.

## Getting Started

### Prerequisites

- Existing `catalog-service` Spring Boot application
- Java 21 installed
- Gradle build tool
- HTTPie or similar HTTP client
- Git and GitHub account

---

# Part 1: Configuration in Spring

## Properties

Spring Boot applications are configured using property files. By default, Spring Boot looks for `application.properties` or `application.yml` in `src/main/resources`. These files contain key-value pairs that control application behavior.

### Custom Properties

While Spring Boot provides many built-in properties (like `server.port` or `spring.application.name`), you'll often need application-specific configuration. Spring Boot makes it easy to define and use custom properties through type-safe configuration beans using the `@ConfigurationProperties` annotation. This annotation binds properties from your configuration files directly to Java objects, giving you compile-time validation and IDE autocomplete support.

#### Enable configuration property scanning

By default, Spring Boot doesn't automatically detect `@ConfigurationProperties` classes - you need to tell it to scan the project to look for them.

Add `@ConfigurationPropertiesScan` to your main application class:

```java
@SpringBootApplication
@ConfigurationPropertiesScan  // Loads configuration data beans in the Spring context
public class CatalogServiceApplication {
  public static void main(String[] args) {
    SpringApplication.run(CatalogServiceApplication.class, args);
  }
}
```

#### Define custom properties in a bean

Now we can create a `@ConfigurationProperties` class which will be detected by Spring. The `@ConfigurationProperties` annotation tells Spring Boot to bind properties from your configuration files to fields in this class. The `prefix` attribute specifies which properties to bind - in this case, all properties starting with `atu.`.

Create a new package `ie.atu.cloudnative.catalogservice.config` and add the class `AtuProperties`:

```java
@ConfigurationProperties(prefix = "atu")  // Binds properties starting with "atu."
public class AtuProperties {
  private String greeting;  // Maps to atu.greeting property

  public String getGreeting() { return greeting; }
  public void setGreeting(String greeting) { this.greeting = greeting; }
}
```

#### Set the property value

In `application.yml`, define the custom property and set a value. We'll set a new value for the default greeting returned by the catalog service:

```yaml
atu:
  greeting: Welcome to the local book catalog!
```

#### Using the custom property

Spring Boot automatically creates a bean from your AtuProperties class and makes it available for dependency injection. You can inject it into any Spring component using constructor injection (the recommended approach).

Inject and use the configuration bean in your controller:

```java
@RestController
public class HomeController {
  private final AtuProperties atuProperties;  // Automatically injected by Spring

  public HomeController(AtuProperties atuProperties) {
    this.atuProperties = atuProperties;
  }

  @GetMapping("/")
  public String getGreeting() {
    return atuProperties.getGreeting();  // Returns the configured greeting
  }
}
```

This approach provides type safety, IDE autocomplete support, and centralized configuration management.

#### Testing the new Property

Run the `catalog-service` and send a HTTP request to verify the new greeting is being retrieved from the config file:

```shell
# start catalog-service
./gradlew bootRun

# in a new terminal send a request
http :9001/
```

You should see a response with the greeting from the config file:

```shell
Welcome to the local book catalog!
```

## Profiles

Profiles allow you to define different configurations for different environments (e.g. development, production, testing). They work by:

- Creating logical groups of beans that are only loaded when a specific profile is active
- Extending this concept to property files, so you can have profile-specific configuration

### Creating a profile-specific configuration

Create a new file `application-dev.yml` in `src/main/resources`. This profile will use a different port number, and set a new greeting:

```yaml
server:
    port: 9002
atu:
    greeting: Welcome to the dev environment book catalog!
```

The filename pattern `application-{profile}.yml` tells Spring Boot this configuration applies only when the `dev` profile is active.

### Activating a profile

There are several ways to activate a profile. The least flexible approach is to hardcode it in `application.yml`:

```yaml
spring:
    profiles:
        active: dev
    application:
        name: catalog_service
```

Test this by running with `./gradlew bootRun` and checking `http :9002/`. You should see the dev greeting on port 9002.

### A better approach: Runtime profile selection

Rather than hardcoding the profile, select it at runtime. First, remove the `spring.profiles.active` property from `application.yml`. Then build the application:

```bash
./gradlew bootJar
```

Run with the profile specified as a command-line argument:

```bash
java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar --spring.profiles.active=dev
```

Test with `http :9002/` - the dev profile is now active, but controlled externally. The same application artifact (jar file) can now be run in different environments with different configuration by selecting the active profile at deplpyment time. This is a key advantage of using external inputs to control configuration, in this case selecting an active profile. We'll now see how to do more with externalised configuration.

## Externalised Configuration

A key principle of cloud-native applications is that the same build artifact should be deployable to any environment. This requires externalizing configuration so it can be provided at deployment time rather than compile time.

### The Configuration Hierarchy

Spring Boot follows a specific precedence order when loading configuration (from lowest to highest priority):

1. Properties files packaged in the JAR
2. Profile-specific properties files
3. Environment variables
4. JVM system properties
5. Command-line arguments

Higher priority sources override lower priority ones, giving you flexible control over configuration.

### Configuration via Command-line Arguments

Command-line arguments provide the highest priority for configuration and are useful for one-off overrides:

```bash
java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar \
    --atu.greeting="Welcome to the catalog from CLI"
```

Test with `http :9001/` - you should see the CLI-provided greeting.

### Configuration via JVM System Properties

JVM system properties are set with the `-D` flag and have slightly lower priority than command-line arguments:

```bash
java -Datu.greeting="Welcome to the catalog from JVM" \
    -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar
```

Test with `http :9001/` to verify the JVM property is used.

JVM properties are usually used to configure the Java runtime environment and framework-level settings, while CLI arguments typically configure application-specific behavior, for example, setting heap size or garbage collector options with JVM properties versus setting application port or database URL with CLI args. This is an example of separation of concerns.

### Configuration via Environment Variables

Environment variables are commonly used in containerized environments. Spring Boot automatically reads environment variables and adds them to its configuration.

Spring Boot uses relaxed binding to map environment variables to properties. For example, `ATU_GREETING` maps to `atu.greeting`.

```bash
# Set environment variable
export ATU_GREETING="Welcome to the catalog from ENV"

# Verify it's set
echo $ATU_GREETING

# Run application
java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar
```

Test with `http :9001/` - the environment variable should be used.

## Task

Practice using environment variables to:

- Set the server port
- Select the active Spring profile

# Part 2: Centralised Configuration

While externalized configuration is powerful, managing configuration files across multiple services and environments becomes challenging. Spring Cloud Config provides a centralized configuration server that stores configuration in a Git repository, giving you version control, auditability, and centralized management.

## Using Git to Store Configuration Data

Configuration data will be stored in a Git repository, providing version control and a single source of truth.

### Create the configuration repository

1. In the [`COMP09034-xx` organization on GitHub](https://github.com/orgs/COMP09034-xx/repositories), create a new repository named `config-repo-YOUR_GITHUB_USERNAME` (e.g., `config-repo-john_french`). This repo should have **public** visibility (for simplicity initially, later Spring Cloud Config Server can be set up to authenticate with Github for access to a private config repo).

1. In this repo, create a file `catalog-service.yml` with default configuration:

```yaml
atu:
  greeting: "Welcome to the catalog from the config server"
```

1. Create a file `catalog-service-prod.yml` for production-specific configuration:

```yaml
atu:
  greeting: "Welcome to the production catalog from the config server"
```

1. Commit and push your changes.

The filename pattern matters: `{application-name}.yml` provides default configuration, while `{application-name}-{profile}.yml` provides profile-specific configuration. Spring Cloud Config merges these files based on the active profile.

### Bootstrap Config Service with Spring Initializr

The configuration server is a separate Spring Boot application that serves configuration data to other applications.

#### Create the config server project

1. In the [`COMP09034-xx` organization](https://github.com/orgs/COMP09034-xx/repositories), create a new repository named `config-service-YOUR_GITHUB_USERNAME`.

1. Clone this repo to your workspace.

1. Navigate to [Spring Initializr](https://start.spring.io/) and configure:
   - **Project**: Gradle - Groovy
   - **Language**: Java
   - **Spring Boot**: 3.x.x (latest stable)
   - **Group**: `ie.atu.cloudnative`
   - **Artifact**: `config-service`
   - **Name**: `config-service`
   - **Packaging**: Jar
   - **Java**: 21
   - **Dependencies**: Config Server

1. Generate and download the project

1. Put the zip file downloaded from Spring Initializr into your repo, extract it, and delete the zip file.

### Enabling the Configuration Server

Turn your Spring Boot application into a configuration server with one annotation:

```java
@SpringBootApplication
@EnableConfigServer  // Enables Spring Cloud Config Server functionality
public class ConfigServiceApplication {
  public static void main(String[] args) {
    SpringApplication.run(ConfigServiceApplication.class, args);
  }
}
```

### Configuring the Configuration Server

Tell the config server where to find configuration data. Create or rename `application.properties` to `application.yml` in `src/main/resources`:

```yaml
server:
  port: 8888

spring:
  application:
    name: config-service
  cloud:
    config:
      server:
        git:
          uri: https://github.com/COMP09034-xx/config-repo-YOUR_GITHUB_USERNAME.git
          default-label: main  # Git branch to use
          timeout: 5
          clone-on-start: true  # Clone repo on startup to fail fast if problems
          force-pull: true  # Always pull latest changes
```

#### Run the config server

```bash
./gradlew bootRun
```

#### Test the config server

The config server exposes configuration through REST endpoints with the pattern: `/{application}/{profile}`.

```bash
# Get default configuration
http :8888/catalog-service/default

# Get production configuration
http :8888/catalog-service/prod
```

The responses show how Spring merges the default and profile-specific configurations.

### Setting up a Configuration Client

Now configure the `catalog-service` to retrieve its configuration from the config server.

**Add Spring Cloud Config client dependency:**

In `catalog-service/build.gradle`, add the Spring Cloud version and dependencies:

```gradle
ext {
  set('springCloudVersion', "2025.0.0")
}

dependencies {
  // ... existing dependencies
  implementation 'org.springframework.cloud:spring-cloud-starter-config'
}

dependencyManagement {
  imports {
    mavenBom "org.springframework.cloud:spring-cloud-dependencies:${springCloudVersion}"
  }
}
```

**Configure the config client:**

Update `catalog-service/src/main/resources/application.yml`:

```yaml
spring:
  application:
    name: catalog-service  # Must match the config file name in the config repo
  config:
    import: "configserver:http://localhost:8888"  # Config server location
```

Spring Boot will now fetch configuration from the config server on startup before initializing the application context.

#### Test the configuration client

1. Ensure the config server is running
1. Build and run the catalog service:

```bash
# In catalog-service directory
./gradlew bootJar
java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar
```

3. Test the catalog service endpoint:

```bash
http :9001/
```

You should see: `Welcome to the catalog from the config server`

4. Now run the catalog service with the production profile:

```bash
java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar --spring.profiles.active=prod
```

5. And test the catalog service endpoint again:

```bash
http :9001/
```

With the production profile active, Catalog Service should retrieve the production config from the Config Server. You should see: `Welcome to the production catalog from the config server`

### Making the Config Client Resilient

When applications depend on external services like a config server, failures become inevitable. You need strategies to handle these failures gracefully.

#### Configure timeouts

Add connection and read timeouts in `application.yml`:

```yaml
spring:
  application:
    name: catalog-service
  config:
    import: "configserver:http://localhost:8888"
    request-connect-timeout: 5000  # 5 seconds to establish connection
    request-read-timeout: 5000  # 5 seconds to read response
```

These timeouts prevent your application from hanging indefinitely if the config server is slow or unresponsive.

**Add retry logic:**

First, add the Spring Retry dependency to `build.gradle`:

```gradle
dependencies {
  // ... existing dependencies
  implementation 'org.springframework.retry:spring-retry'
}
```

Then configure retry behavior in `application.yml`:

```yaml
spring:
  application:
    name: catalog-service
  config:
    import: "configserver:http://localhost:8888"
    request-connect-timeout: 5000
    request-read-timeout: 5000
    fail-fast: true  # Fail startup if config server unreachable (recommended for production)
    retry:
      max-attempts: 6  # Total of 6 attempts (1 initial + 5 retries)
      initial-interval: 1000  # Wait 1 second before first retry
      max-interval: 2000  # Maximum wait between retries
      multiplier: 1.1  # Increase wait time by 10% each retry (exponential backoff)
```

This retry logic helps handle transient failures, giving the config server time to recover.

### Refresh Configuration at Runtime

One powerful feature of centralized configuration is the ability to update configuration without restarting applications. This is critical for cloud environments where you need to adjust settings dynamically.

#### Expose the refresh endpoint

Spring Boot Actuator provides a `/actuator/refresh` endpoint that triggers configuration reload. Enable it in `application.yml`:

```yaml
management:
  endpoints:
    web:
      exposure:
        include: health,info,metrics,refresh  # Expose refresh endpoint
```

#### Test configuration refresh

1. Restart the catalog service
2. Update the configuration in your Git repository (`config-repo`). Change `catalog-service.yml`:

```yaml
atu:
  greeting: "Welcome to the catalog from the fresh config server"
```

3. Commit and push the change to GitHub

4. Check the config server - it should return the updated value:

```bash
http :8888/catalog-service/default
```

5. Check the catalog service - it still has the old value:

```bash
http :9001/
```

6. Trigger a refresh by POSTing to the actuator endpoint:

```bash
http POST :9001/actuator/refresh
```

7. Check the catalog service again:

```bash
http :9001/
```

The configuration is now updated without restarting the application!

We did have to manually tell the Catalog Service to refresh its configuration from the Config S. In real deployments, changes to configuration git repositories would triggr downstream notifications via WebHooks so that an automatic refresh of application config would be triggered.

**Summary of what we've achieved:**

- Updated application configuration at runtime
- No restart required
- No rebuild required  
- Changes are traceable through Git
- Perfect for cloud environments where minimizing downtime is critical

## Reflection Questions

1. What are the advantages of using profiles over maintaining separate configuration files for each environment?

2. Why is the precedence order of configuration sources important? Give an example where it would be useful.

3. How does storing configuration in Git improve upon storing it in property files?

4. What are the trade-offs of using `fail-fast: true` in the config client? When might you want to set it to `false`?

5. The refresh mechanism requires manually triggering the `/actuator/refresh` endpoint. How might you automate this in a production environment?

## What You've Learned

- How to use Spring profiles to manage environment-specific configuration
- How to create type-safe custom configuration properties
- The hierarchy of configuration sources in Spring Boot
- How to externalize configuration using environment variables, JVM properties, and command-line arguments
- How to implement centralized configuration management with Spring Cloud Config
- How to refresh application configuration without restarts
- Resilience patterns for configuration clients (timeouts and retries)

## Additional Resources

- [Spring Boot Externalized Configuration](https://docs.spring.io/spring-boot/docs/current/reference/html/features.html#features.external-config)
- [Spring Cloud Config Documentation](https://docs.spring.io/spring-cloud-config/docs/current/reference/html/)
- [The Twelve-Factor App - Config](https://12factor.net/config)
- [Spring Boot Profiles](https://docs.spring.io/spring-boot/docs/current/reference/html/features.html#features.profiles)
