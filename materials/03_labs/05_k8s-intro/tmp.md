        readinessProbe:
          httpGet:
            path: /actuator/health
            port: 9001
          initialDelaySeconds: 20
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 3   


          Note the readinessProbe configuration. This tells Kubernetes to check the Spring Boot Actuator health endpoint before considering a Pod ready to receive traffic. We'll explore this in more detail later in the lab.