FROM maven:3.9-eclipse-temurin-21
WORKDIR /work
CMD ["bash", "-c", "cp -r /work/solution /tmp/solution && cp -r /work/tests/hidden/* /tmp/solution/src/test/java/taskforge/ && cd /tmp/solution && mvn test -B"]
