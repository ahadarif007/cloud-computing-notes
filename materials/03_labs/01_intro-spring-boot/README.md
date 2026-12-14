<img src="./atuLogo2.jpg" height="200" align="centre"/>

# ATU Cloud Native Computing

# Lab - Introduction to Cloud Native Java Development with Spring Boot

## Lab Objectives

In this lab you'll:

- Set up a development environment for developing cloud-native applications, using Windows Subsystem for Linux (WSL), Java and an IDE (Visual Studio Code or IntelliJ).
- Configure Git, Java JDK, and Gradle in the WSL environment
- Create your first Spring Boot microservice application using Spring Initializr
- Build and test a skeleton RESTful API using Spring Boot
- Compare cloud-native approaches with traditional application development models
- Experience the benefits of embedded servers and auto-configuration

## Introduction

Cloud-native applications are designed from the ground up to take advantage of cloud computing architectures and practices. Modern cloud-native development typically occurs in Linux environments, even when developers use Windows as their primary operating system. This lab establishes a professional development setup that mirrors industry practices by combining the familiarity of Windows with the power of Linux tooling through WSL2.

Traditional enterprise applications often require complex deployment procedures, external application servers, and extensive configuration files. Cloud-native applications, in contrast, use frameworks like Spring Boot that provide opinionated defaults, embedded servers, and simplified configuration. This enables developers to create production-ready applications with minimal setup, embodying key cloud-native principles like "convention over configuration" and embedded runtime environments.

VSCode with WSL integration provides a lightweight, fast, and highly extensible development environment that's widely adopted in the industry. This setup supports modern cloud-native practices including container development, Linux-first tooling, better development-to-production parity, and performance benefits for file-intensive operations.

## Getting Started

### Prerequisites

- Windows 11 (*nix users can skip WSL install)
- At least 8GB RAM (16GB recommended)
- Administrator access on your Windows machine
- Stable internet connection

## Part 1 - Installing Windows Subsystem for Linux (WSL2)

*nix users can skip ahead to Part 2

### Enable WSL

- Open PowerShell as Administrator
  - Right-click the Start button and select "Windows PowerShell (Admin)"
  - Or press `Win + X` and select "Windows PowerShell (Admin)"
- List available Linux distributions

```powershell
wsl --list --online
```

This will show available distributions like Ubuntu, Debian, openSUSE, Alpine, and others.

- Install WSL with default Ubuntu distribution

```powershell
wsl --install
```

**Restart your computer** when prompted

- Complete Ubuntu setup
  - After restart, Ubuntu will launch automatically
  - Create a username (lowercase, no spaces)
  - Create a password (you won't see characters as you type - this is normal)
  - Remember these credentials!

### Verify WSL Installation

- Check WSL version (run in powershell):

```powershell
wsl --version
```

- List installed distributions

```powershell
wsl --list --verbose
```

- Ensure Ubuntu is using WSL 2

```powershell
wsl --set-version Ubuntu 2
```

- Open Ubuntu terminal (from Start menu or type `wsl` in PowerShell)
You should now have a Linux bash prompt

**All subsequent commands are Linux commands unless indicated otherwise**

- Update package lists

```bash
sudo apt update && sudo apt upgrade -y
```

### Part 1 Checkpoint

- WSL2 is installed and Ubuntu is running  
- You can log into Ubuntu and see the bash prompt

## Part 2: Setting Up Java Development Environment in WSL

### 2.1 Install essential development tools

- Install basic command line utilities (if not already installed)

```bash
sudo apt install -y curl wget git build-essential unzip
```

- 'SDKMAN!' is a command-line tool that makes it easy to install, switch, and manage multiple versions of Java, Maven, Gradle, and other JVM development tools.

```bash
curl -s "https://get.sdkman.io" | bash
source "$HOME/.sdkman/bin/sdkman-init.sh"
sdk install gradle
gradle -v
```

### 2.2 Install OpenJDK and Build Tools

- Install OpenJDK 21:
  
```bash
sdk install java 21-tem
```

- Verify Java installation:
  
```bash
java -version
javac -version
echo $JAVA_HOME
```

- Install Gradle using SDKMAN:
 
Gradle is a powerful build automation tool that manages compiling, testing, packaging, and dependency management for Java and other software projects.

```bash
sdk install gradle
gradle -v
```

### Part 2 Checkpoint

- Java 21 is installed and working in WSL  
- Gradle is installed and working

## Part 3 - Installing and Configuring an IDE

Recommend IDEs are IntelliJ IDEA (Community Edition) or VSCode. With either IDE Windows users will use its built in WSL integration to develop in a Linux environment on their Windows machines

The guide below discusses installation and configuration of VSCode for Java development on WSL. A similar process can be followed for IntelliJ IDEA.

### Installing Visual Studio Code

- Download VS Code:
  - Visit: https://code.visualstudio.com/
  - Download the Windows x64 installer
  - **Important**: During installation, check "Add to PATH" option

- Install VS Code:
  - Run the installer with default settings
  - Launch VS Code after installation

### Install Essential Extensions

- Install WSL extension:
  - Open VS Code
  - Click Extensions icon (Ctrl+Shift+X)
  - Search for "WSL" and install the official Microsoft WSL extension

- Install Java extensions:
  - Search for "Extension Pack for Java" by Microsoft
  - Install this pack (includes Language Support, Debugger, Test Runner, Maven, Gradle)

- Install Spring Boot extensions:
  - Search for "Spring Boot Extension Pack" by VMware
  - Install this pack (includes Spring Boot Tools, Spring Initializr, Spring Boot Dashboard)

- Install additional useful extensions:  
  - "Remote Development" by Microsoft (includes WSL, SSH, Containers)

### Configure WSL Integration

- Connect to WSL:
  - Press `Ctrl+Shift+P` to open Command Palette
  - Type "WSL: Connect to WSL" and select it
  - VS Code will open a new window connected to WSL

- Verify WSL connection:
  - Look for "WSL: Ubuntu" in the bottom-left corner of VS Code
  - Open terminal (Ctrl+`) - should show Ubuntu bash prompt

- Install Java extensions in WSL:
  - In the WSL-connected VS Code window
  - Go to Extensions (Ctrl+Shift+X)
  - You'll see some extensions need to be "Install in WSL"
  - Install "Extension Pack for Java" and "Spring Boot Extension Pack" in WSL

### Part 3 Checkpoint

- VS Code is installed with essential extensions  
- WSL integration is working  
- Java extensions are installed in both Windows and WSL  
- Can connect to and work in WSL environment

## Part 4: Setting Up SSH Keys for GitHub Access

To streamline your workflow and securely interact with GitHub repositories, you need to set up SSH keys. This allows you to authenticate with GitHub without entering your username and password every time. See the Github docs on [Connecting to GitHub with SSH.](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

### Generate an SSH Key Pair

1. **Open your WSL terminal**:
   - Ensure you're in the WSL environment.

2. **Generate a new SSH key pair** (WSL Command):
   ```bash
   ssh-keygen -t ed25519 -C "your.email@atu.ie"
   ```

3. **Start the SSH agent** (WSL Command):
   ```bash
   eval "$(ssh-agent -s)"
   ```

4. **Add your SSH private key to the agent** (WSL Command):
   ```bash
   ssh-add ~/.ssh/id_ed25519
   ```

### Add Your SSH Key to GitHub

1. **Copy your public SSH key** (WSL Command):
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```
   - Copy the output of this command to your clipboard.

2. **Add the key to your GitHub account**:
   - Go to GitHub SSH Key Settings.
   - Click **New SSH Key**.
   - Paste the copied key into the "Key" field.
   - Add a descriptive title (e.g., "WSL SSH Key").
   - Click **Add SSH Key**.

3. **Test your SSH connection** (WSL Command):
   ```bash
   ssh -T git@github.com
   ```
- If successful, you'll see a message like:
    ```
    Hi [your-username]! You've successfully authenticated, but GitHub does not provide shell access.
    ```

### Why Use SSH Keys?

Using SSH keys simplifies authentication and enhances security when working with GitHub repositories. This is especially useful for cloning, pushing, and pulling code without repeatedly entering your credentials.

For more details, refer to the [GitHub Documentation on SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

### Checkpoint
- SSH key pair generated and added to GitHub  
- SSH connection to GitHub verified  
- Ready to clone and push repositories securely

## Part 6: Creating Your First Cloud-Native Spring Boot Application

### Set Up Project Workspace

1. **Create a standard project structure in WSL** (WSL Command):
   ```bash
   mkdir -p ~/projects/cloud-native-labs
   cd ~/projects/cloud-native-labs
   ```

2. **Configure Git in WSL** (WSL Command):
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@atu.ie"
   ```

4. **Clone this repository to your workspace**
- Copy the SSH clone URL for your repo.
- Clone it to your workspace using `git` command line:
    ```bash
    git clone <CLONE URL FOR YOUR REPO>
    ```

3. **Open the workspace in VS Code**:
   - In VS Code (connected to WSL), go to File → Open Folder
   - Navigate to `/home/[username]/projects/cloud-native-labs/introduction`
   - Click "OK"

### Create Project Using Spring Initializr Web Interface
Spring Initializr is a web-based tool that generates starter Spring Boot projects with your chosen dependencies and configuration. It's essentially a project scaffolding service where you:
- Select your project metadata (group, artifact, name)
- Choose your build tool (Maven or Gradle)
- Pick your Java version
- Add dependencies (web, database, security, etc.)
- Generate and download a ready-to-run project structure

You can access it at start.spring.io or through IDEs like IntelliJ IDEA and VS Code. It saves time by setting up the basic project structure, configuration files, and dependency management so you can start coding immediately rather than manually configuring a Spring Boot project from scratch.

1. **Navigate to Spring Initializr**:
   - Open your web browser and go to [https://start.spring.io](https://start.spring.io)

2. **Configure the project**:
   - **Project**: Gradle - Groovy
   - **Language**: Java
   - **Spring Boot**: 3.x.x (latest stable version, *not* SNAPSHOT)
   - **Project Metadata**:
     - **Group**: ie.atu.cloudnative
     - **Artifact**: catalog-service
     - **Name**: catalog-service
     - **Description**: Catalog Service
     - **Package name**: ie.atu.cloudnative.catalogservice
     - **Packaging**: Jar
     - **Java**: 21

3. **Add dependencies** (click "ADD DEPENDENCIES" button):
    - **Spring Web** - Build web, including RESTful, applications using Spring MVC
    - **Spring Boot Actuator** - Supports built in endpoints for monitoring and health
    - **Spring Boot DevTools** - Provides fast application restarts and configurations for enhanced development experience
4. **Generate the project**:
   - Click the "GENERATE" button
   - A zip file `catalog-service.zip` will be downloaded to your Downloads folder

5. **Extract and move the project** (WSL Command):
   ```bash
   # Copy the zip file from the Windows Downloads folder to your WSL projects directory
   cp /mnt/c/Users/$(whoami)/Downloads/catalog-service.zip ~/projects/cloud-native-labs/
   
   # Navigate to your projects directory
   cd ~/projects/cloud-native-labs/
   
   # Extract the project
   unzip catalog-service.zip
   
   # Remove the zip file
   rm catalog-service.zip
   
   # Navigate into the project
   cd catalog-service
   ```

6. **Open the project in VS Code**:
   - In VS Code (connected to WSL), go to File → Open Folder
   - Navigate to `/home/[username]/projects/cloud-native-labs/catalog-service`
   - Click "OK"

### Explore the Generated Project Structure

The Spring Initializr creates a standard Gradle project structure that follows cloud-native conventions:

```
catalog-service/
├── .gradle/
├── gradle/
│   └── wrapper/
│       ├── gradle-wrapper.jar
│       └── gradle-wrapper.properties
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── ie/atu/cloudnative/catalogservice/
│   │   │       └── CatalogServiceApplication.java
│   │   └── resources/
│   │       ├── static/
│   │       ├── templates/
│   │       └── application.properties
│   └── test/
│       └── java/
│           └── ie/atu/cloudnative/catalogservice/
│               └── CatalogServiceApplicationTests.java
├── .gitignore
├── build.gradle
├── gradlew
├── gradlew.bat
├── HELP.md
└── settings.gradle
```

**Key files to understand**:

- **CatalogServiceApplication.java**: Main application class with `@SpringBootApplication` annotation
- **build.gradle**: Gradle configuration with Spring Boot dependencies and plugins
- **application.properties**: Configuration file for application settings
- **gradlew**: Gradle wrapper for consistent builds across environments
- **settings.gradle**: Project settings and name configuration

### 6.4: Understanding the Build Configuration

Examine the generated `build.gradle` file:

```gradle
plugins {
	id 'java'
	id 'org.springframework.boot' version '3.5.6'
	id 'io.spring.dependency-management' version '1.1.7'
}

group = 'ie.atu.cloudnative'
version = '0.0.1-SNAPSHOT'

java {
	toolchain {
		languageVersion = JavaLanguageVersion.of(21)
	}
}

repositories {
	mavenCentral()
}

dependencies {
	implementation 'org.springframework.boot:spring-boot-starter-actuator'
	implementation 'org.springframework.boot:spring-boot-starter-web'
	developmentOnly 'org.springframework.boot:spring-boot-devtools'
	testImplementation 'org.springframework.boot:spring-boot-starter-test'
	testRuntimeOnly 'org.junit.platform:junit-platform-launcher'
}

tasks.named('test') {
	useJUnitPlatform()
}
```

**Key elements**:
- **Plugins**: Spring Boot plugin for building executable JARs, dependency management
- **Dependencies**: Spring Web for REST APIs, Actuator for monitoring, DevTools for development
- **Java 21**: Configured as the source compatibility version

Examine the generated `CatalogServiceApplication.java`:

```java
package ie.atu.cloudnative.catalogservice;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class CatalogServiceApplication {

    public static void main(String[] args) {
        SpringApplication.run(CatalogServiceApplication.class, args);
    }

}
```

The `@SpringBootApplication` annotation combines three important annotations:
- `@Configuration`: Enables Java-based configuration
- `@EnableAutoConfiguration`: Enables Spring Boot's auto-configuration
- `@ComponentScan`: Enables component scanning for dependency injection

### Run the Application for the First Time

1. **Wait for Java project initialization**:
   - VS Code will show "Building workspace" in the bottom status bar
   - Wait for this to complete before proceeding

2. **Run using VS Code** (WSL Command):
   - Look for "Spring Boot Dashboard" in the Explorer panel
   - Find your `catalog-service` app
   - Click the play button next to it

3. **Alternative: Using Terminal** (WSL Command):
   ```bash
   # Navigate to project directory
   cd ~/projects/cloud-native-labs/catalog-service
   
   # Run the application using Gradle wrapper
   ./gradlew bootRun
   ```

4. **Observe the startup logs**:
   ```
   INFO --- [main] i.a.c.c.CatalogServiceApplication: Starting CatalogServiceApplication
   INFO --- [main] o.s.b.w.embedded.tomcat.TomcatWebServer: Tomcat initialized with port(s): 8080 (http)
   INFO --- [main] o.apache.catalina.core.StandardService: Starting service [Tomcat]
   INFO --- [main] i.a.c.c.CatalogServiceApplication: Started CatalogServiceApplication in 2.847 seconds
   ```

5. **Test the running application**:
   - Visit `http://localhost:8080` in your browser
   - You'll see an error page because we haven't defined any endpoints yet
   - This confirms the embedded web server is running

6. **Stop the application** with `Ctrl+C`

### Checkpoint
- Spring Boot project created successfully  
- Application runs in WSL environment  
- Embedded Tomcat server starts automatically  
- Can access the application in browser

## Part 7: Creating REST Endpoints

### Create a REST Controller

1. **Create controller package**:
   - Right-click on `src/main/java/ie/atu/cloudnative/catalogservice`
   - Select "New Folder" → name it `controller`

2. **Create `HomeController.java`**:
   - Right-click on the `controller` folder
   - Select "New File" → name it `HomeController.java`
   - Add the following content:

```java
package ie.atu.cloudnative.catalogservice.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;
import java.net.InetAddress;
import java.net.UnknownHostException;

@RestController
public class HomeController {

    @GetMapping("/")
    public String getGreeting() {
        return "Welcome to the Cloud Native Book Catalog!";
    }

    @GetMapping("/greeting/{name}")
    public String getPersonalGreeting(@PathVariable String name) {
        return "Hello " + name + ", welcome to the book catalog!";
    }

    @GetMapping("/health")
    public String health() throws UnknownHostException {
        String hostname = InetAddress.getLocalHost().getHostName();
        return "Application is healthy and running on: " + hostname + 
               " (" + System.getProperty("os.name") + ")";
    }
}
```

### Understanding the Annotations

- **@RestController**: Combines `@Controller` and `@ResponseBody`, indicating this class handles web requests and returns data directly
- **@GetMapping("/")**: Maps HTTP GET requests to the root path ("/") to this method
- **@PathVariable**: Extracts values from the URL path and binds them to method parameters

###  Test the REST Endpoints

1. **Restart the application** (WSL Command):
   ```bash
   ./gradlew bootRun
   ```

2. **Test using curl** (WSL Command):
   ```bash
   curl http://localhost:8080/
   curl http://localhost:8080/greeting/Alice
   curl http://localhost:8080/health
   ```

3. **Expected outputs**:
   ```
   Welcome to the Cloud Native Book Catalog!
   Hello Alice, welcome to the book catalog!
   Application is healthy and running on: ubuntu-hostname (Linux)
   ```

4. **Test in browser**:
   - Visit `http://localhost:8080/`
   - Visit `http://localhost:8080/greeting/YourName`
   - Visit `http://localhost:8080/health`

### Add Spring Boot Actuator Endpoints

Spring Boot Actuator provides production-ready features like health checks and metrics.

1. **Test the actuator health endpoint**:
   ```bash
   curl http://localhost:8080/actuator/health
   ```

2. **Expected output**:
   ```json
   {"status":"UP"}
   ```

3. **Enable additional actuator endpoints** by editing `application.properties`:
   ```properties
   management.endpoints.web.exposure.include=health,info,metrics
   spring.application.name=catalog-service
   server.port=8080
   ```

4. **Restart and test additional endpoints**:
   ```bash
   curl http://localhost:8080/actuator/info
   curl http://localhost:8080/actuator/metrics
   ```

### Checkpoint
- REST controller created with multiple endpoints  
- Can test endpoints using curl and browser  
- Spring Boot Actuator health checks working  
- Application provides production-ready monitoring endpoints

## Part 8: Debugging and Development Workflow

### Debugging in VS Code

1. **Set a breakpoint**:
   - Open `HomeController.java`
   - Click in the left margin next to a line in the `getPersonalGreeting()` method
   - A red dot should appear (breakpoint)

2. **Start debug mode**:
   - Press F5 or go to Run → Start Debugging
   - VS Code will start the application in debug mode

3. **Trigger the breakpoint**:
   - Visit `http://localhost:8080/greeting/Debug` in browser
   - VS Code should stop at your breakpoint
   - Explore the debugging features (variables, call stack, etc.)

### Hot Reload with DevTools

Spring Boot DevTools enables automatic application restarts when code changes.

1. **Make a change to the controller**:
   - Modify the greeting message in `getGreeting()` method
   - Save the file

2. **Observe automatic restart**:
   - Check the console output for restart logs
   - Test the endpoint to see your changes

### Building the Application

1. **Create an executable JAR** (WSL Command):
   ```bash
   ./gradlew clean build
   ```

2. **Locate the built JAR**:
   ```bash
   ls -la build/libs/
   ```
   
   You should see `catalog-service-0.0.1-SNAPSHOT.jar`

3. **Run the JAR directly** (WSL Command):
   ```bash
   java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar
   ```

4. **Test that it works the same as before**:
   ```bash
   curl http://localhost:8080/
   ```

This JAR file is completely self-contained and can run on any machine with Java installed, demonstrating the portability aspect of cloud-native applications.

### Checkpoint
- Can debug Spring Boot application in VS Code  
- Hot reload works with DevTools  
- Can build self-contained executable JAR  
- JAR runs independently without build tools

## Part 9: Understanding Cloud-Native Characteristics

### Traditional vs Cloud-Native Comparison

**Traditional Java Web Applications** typically required:
- External application server (Tomcat, WebLogic, WebSphere)
- Complex deployment descriptors (web.xml, application.xml)
- Server-specific configuration and tuning
- Separate deployment artifacts (.war files deployed to servers)
- Environment-specific configuration within the application

**Cloud-Native Spring Boot Applications** demonstrate modern principles:
- **Embedded runtime**: Server is part of the application
- **Minimal configuration**: Convention over configuration reduces boilerplate
- **Self-contained deployment**: Single JAR includes everything needed
- **Externalized configuration**: Environment-specific settings via properties/environment variables
- **Production-ready features**: Health checks, metrics, and monitoring built-in

### Configuration Externalization

1. **Override configuration with environment variables** (WSL Command):
   ```bash
   export SERVER_PORT=9000
   export SPRING_APPLICATION_NAME=my-catalog-service
   java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar
   ```

2. **Test on the new port**:
   ```bash
   curl http://localhost:9000/
   ```

3. **Override using command line arguments**:
   ```bash
   java -jar build/libs/catalog-service-0.0.1-SNAPSHOT.jar --server.port=9001
   ```

This demonstrates how cloud-native applications externalize configuration for different environments without code changes.

### Checkpoint
- Understand embedded server benefits  
- Experience configuration externalization  
- Compare traditional vs cloud-native approaches  
- See production-ready features in action

## Part 9: Version Control
An ideal workflow involved committing to a version control system regularly. For this lab, we'll just commit the finished product at the end, but it future labs you should make regular commits at various checkpoints throughout the lab.

**Stage the changes**
```bash
git add .
```

**Commit them to the locol repository**
```bash
git commit -m "Completed introduction lab"
```

**Push the changes to Github**
```bash
git push
```

## Testing Your Complete Setup

### Verification Checklist

**WSL Environment**:
- [ ] Ubuntu is installed and running
- [ ] Can access Linux terminal
- [ ] Java 21 is installed and JAVA_HOME is set
- [ ] Gradle works correctly

**Visual Studio Code**:
- [ ] Essential extensions installed in both Windows and WSL
- [ ] WSL integration working (can see "WSL: Ubuntu" in status bar)
- [ ] Java language support active
- [ ] Spring Boot tools working

**Spring Boot Application**:
- [ ] Project builds successfully
- [ ] Application runs in WSL environment
- [ ] Can access REST endpoints in browser
- [ ] Actuator endpoints work: `http://localhost:8080/actuator/health`
- [ ] Debugging works with breakpoints
- [ ] Can build and run executable JAR

**Cloud-Native Features**:
- [ ] Embedded Tomcat server starts automatically
- [ ] Configuration can be externalized
- [ ] Application is self-contained
- [ ] Hot reload works for development

## Reflection Questions

Consider these questions as you complete the lab:

1. **Development Environment**: How does the WSL + VS Code setup benefit cloud-native development compared to traditional Windows-only development?

2. **Embedded Server Benefits**: What advantages does an embedded web server provide over traditional deployment models for cloud environments?

3. **Configuration Management**: How does Spring Boot's approach to configuration support cloud deployment patterns like containers and orchestration?

4. **Development Experience**: How does the Spring Boot development experience with auto-configuration differ from traditional Java web development?

5. **Deployment Simplicity**: What makes the Spring Boot JAR file more suitable for cloud deployments than traditional WAR files?

6. **Production Readiness**: How do features like Actuator endpoints support cloud-native operational requirements?

## What You've Learned

This comprehensive lab has established both a professional development environment and your first cloud-native application. You now have:

1. **Modern development tooling** - VS Code with WSL integration for cross-platform development
2. **Cloud-native development environment** - Linux-based tooling that mirrors production environments
3. **Spring Boot fundamentals** - Understanding of auto-configuration, embedded servers, and convention over configuration
4. **REST API development** - Experience building and testing HTTP endpoints
5. **Production-ready features** - Health checks, metrics, and monitoring capabilities
6. **Deployment artifacts** - Self-contained JAR files suitable for cloud deployment

This foundational setup ensures you're prepared for the full cloud-native development lifecycle with a modern, efficient development environment and understanding of cloud-native application principles.

## Additional Resources

- **VS Code Documentation**: https://code.visualstudio.com/docs
- **VS Code Java Tutorial**: https://code.visualstudio.com/docs/java/java-tutorial
- **WSL Documentation**: https://docs.microsoft.com/en-us/windows/wsl/
- **Spring Boot Documentation**: https://spring.io/projects/spring-boot
- **Spring Boot with VS Code**: https://code.visualstudio.com/docs/java/java-spring-boot
- **Spring Boot Actuator**: https://docs.spring.io/spring-boot/docs/current/reference/html/actuator.html

---

**Lab Complete** 

You now have a professional cloud-native Java development environment and have built your first Spring Boot microservice, ready for advanced cloud-native development.
