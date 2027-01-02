# Testcontainers explained: test Spring Boot against a real PostgreSQL

Files from the Zero Cost AI video **"Testcontainers Explained: Test Spring Boot with a Real PostgreSQL"**.

A small Spring Boot 4.2 app stores books in PostgreSQL. Its repository test starts a real PostgreSQL 17
in Docker with Testcontainers, and `@ServiceConnection` connects Spring Boot to it: no database to install,
no H2, no mocks.

## Use it

| File | What it does |
|---|---|
| [`pom.xml`](example-files/books-app/pom.xml) | Spring Boot 4.2.1 + the three test dependencies: `spring-boot-testcontainers`, `testcontainers-junit-jupiter`, `testcontainers-postgresql` |
| [`Book.java`](example-files/books-app/src/main/java/com/example/books/Book.java) | The JPA entity: title and author |
| [`BookRepository.java`](example-files/books-app/src/main/java/com/example/books/BookRepository.java) | Spring Data repository with `findByAuthor` |
| [`application.properties`](example-files/books-app/src/main/resources/application.properties) | The app's normal database settings (replaced in the test) |
| [`BookRepositoryTest.java`](example-files/books-app/src/test/java/com/example/books/BookRepositoryTest.java) | The test: `@Testcontainers`, `@Container`, `@ServiceConnection` |

1. Start Docker (Docker Desktop on Windows and Mac).
2. In `example-files/books-app`, run `./mvnw test` (`mvnw.cmd test` in Windows cmd).
3. Testcontainers starts `postgres:17-alpine`, the test runs against it, and you see `Tests run: 1, Failures: 0` and `BUILD SUCCESS`.
   The first run downloads the image, so it takes longer.

- The `./mvnw test` output in the video is typical Testcontainers output: the project was compiled for the video, and the failing run without a container is real, but the passing run is shown, not recorded.
- You need JDK 25 or newer (`java -version`) and a running Docker.
- To use your own database version, change `postgres:17-alpine` in the test to the image you run in production.
- No PostgreSQL install is needed: the `localhost:5432` settings in `application.properties` are only used when you run the app itself.

## Files in this folder

- `testcontainers-spring-boot.mp4`: the video
- `testcontainers-spring-boot.srt`: subtitles
- `script.json`: the video script (made with the claude-expert-video skill)
- `example-files/books-app/`: the demo project (the password `books` is a local demo value, not a secret)

## Learn more

- [Testcontainers in Spring Boot (service connections)](https://docs.spring.io/spring-boot/reference/testing/testcontainers.html)
- [Testcontainers JUnit 5 integration](https://java.testcontainers.org/test_framework_integration/junit_5/)
- [Testcontainers networking: random host ports](https://java.testcontainers.org/features/networking/)
