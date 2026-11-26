FROM maven:3.9-eclipse-temurin-21
WORKDIR /work

# Pre-fetch dependencies AND the surefire plugin for offline mode
RUN mkdir -p /tmp/dummy/src/test/java/test && cd /tmp/dummy && \
    printf '<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>test</groupId><artifactId>test</artifactId><version>1.0</version><dependencies><dependency><groupId>org.junit.jupiter</groupId><artifactId>junit-jupiter</artifactId><version>5.10.2</version><scope>test</scope></dependency></dependencies></project>' > pom.xml && \
    printf 'package test; public class DummyTest { @org.junit.jupiter.api.Test public void test() {} }' > src/test/java/test/DummyTest.java && \
    mvn test -B

CMD ["bash", "-c", "cp -r /work/solution /tmp/solution && cp -r /work/tests/hidden/* /tmp/solution/src/test/java/taskforge/ && cd /tmp/solution && mvn test -B -o"]
