---
title: Testcontainers Explained: Test Spring Boot with a Real PostgreSQL
subtitle: What Testcontainers is, how it works, and how to test a Spring Boot repository against a real database in 5 steps.
tags: Spring Boot, Java, Testing, Docker, Software Development
video: https://www.youtube.com/watch?v=1qrxM71Ir3Q
slug: testcontainers-spring-boot
---

Your tests pass on your laptop. Then the app hits the real database, and it breaks.

Or worse: your tests can't even start, because there's no database running.

In this article, I'll explain what Testcontainers is and how it works. Then we'll test a real Spring Boot repository against a real PostgreSQL database, step by step.

🎥 **Prefer video?** Watch the full tutorial here:

{VIDEO}

## What is Testcontainers?

**Testcontainers** is a Java library that starts real services for your tests, inside Docker containers.

- **Real services**: a real PostgreSQL, a real Kafka, a real Redis. Anything that has a Docker image.
- **Throwaway**: each one is created for your tests, and removed when they're done.
- **Controlled from your test code**: no database to install, no script to run first.

![Testcontainers: real services in Docker, started by your tests](images/01-what-is-it.jpg)

## How it works

Here's what happens when you run a Testcontainers test:

1. **Start**: Testcontainers asks Docker to start the image you chose, here `postgres:17-alpine`.
2. **Wait and map the port**: it waits until the database is ready, and maps port 5432 to a random free port on your machine, so it never clashes with anything else that's running.
3. **Connect**: Spring Boot's `@ServiceConnection` hands the database address, user name and password to your app.
4. **Clean up**: when the tests finish, the container is stopped and removed.

So every run starts from a fresh, real database.

![What happens when a Testcontainers test runs](images/02-how-it-works.jpg)

## When should you use it?

- **Plain unit tests with mocks**: for pure business logic. They're fast, and they don't need a database.
- **H2, an in-memory database**: many projects test the database layer with it. But H2 is not PostgreSQL. A query that works in H2 can behave differently, or fail, in production.
- **Testcontainers**: when your code talks to a real service: repositories, custom queries, migrations. The one requirement is Docker, on your laptop and in your CI.

![H2 or mocks vs Testcontainers](images/03-when-to-use.jpg)

## Our example: a book repository

A Spring Boot app stores books in PostgreSQL. A `Book` entity has a title and an author:

```java
package com.example.books;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.Id;

@Entity
public class Book {
    @Id @GeneratedValue
    private Long id;
    private String title;
    private String author;

    protected Book() {}

    public Book(String title, String author) {
        this.title = title;
        this.author = author;
    }

    public String getTitle() { return title; }
    public String getAuthor() { return author; }
}
```

And a Spring Data repository with one query method. Spring writes the SQL from the method name:

```java
package com.example.books;

import java.util.List;
import org.springframework.data.jpa.repository.JpaRepository;

public interface BookRepository extends JpaRepository<Book, Long> {
    List<Book> findByAuthor(String author);
}
```

![The Spring Data repository with findByAuthor](images/04-repository.jpg)

The app connects to PostgreSQL on localhost, port 5432:

```properties
spring.datasource.url=jdbc:postgresql://localhost:5432/books
spring.datasource.username=books
spring.datasource.password=books
spring.jpa.hibernate.ddl-auto=update
```

I write a test that saves two books, then checks that `findByAuthor` returns only *Emma*, by Jane Austen. I run it with `./mvnw test`, and:

```
[ERROR] Connection to localhost:5432 refused.
[ERROR] Tests run: 1, Failures: 0, Errors: 1
[ERROR] BUILD FAILURE
```

Connection refused. There's no database on my machine, so Spring can't even start.

![Without a database, the test can't start](images/05-connection-refused.jpg)

I could install PostgreSQL, create the user, and remember to start it before every test run. And so would every teammate, and the CI server. Testcontainers does all of that for us.

## Step 1: Add the dependencies

In the `pom.xml`, add three test dependencies:

```xml
<dependency>
  <groupId>org.springframework.boot</groupId>
  <artifactId>spring-boot-testcontainers</artifactId>
  <scope>test</scope>
</dependency>
<dependency>
  <groupId>org.testcontainers</groupId>
  <artifactId>testcontainers-junit-jupiter</artifactId>
  <scope>test</scope>
</dependency>
<dependency>
  <groupId>org.testcontainers</groupId>
  <artifactId>testcontainers-postgresql</artifactId>
  <scope>test</scope>
</dependency>
```

- **spring-boot-testcontainers** connects Spring Boot to the containers.
- **testcontainers-junit-jupiter** starts and stops them with your JUnit 5 tests.
- **testcontainers-postgresql** gives you a ready-made PostgreSQL container.

No version numbers: the Spring Boot parent (4.2.1 here) already manages them.

![The three test dependencies in the pom.xml](images/06-dependencies.jpg)

## Step 2: Start a container from the test

Add `@Testcontainers` on the test class. It tells JUnit to manage the containers in this class. Then declare the container:

```java
@SpringBootTest
@Testcontainers
class BookRepositoryTest {

    @Container
    @ServiceConnection
    static PostgreSQLContainer postgres = new PostgreSQLContainer("postgres:17-alpine");
```

- **The image name** picks the exact database: PostgreSQL 17. Use the same version as production.
- **@Container** marks the field that Testcontainers starts and stops.
- **static**: a static container starts once, before the first test, and it's shared by every test in the class. Without `static`, you'd get a new database for every single test method.

![A static PostgreSQL container: one per test class](images/07-static-container.jpg)

## Step 3: Connect Spring to the container

That's the job of **@ServiceConnection**. Spring Boot reads the container's real address, user name and password, and uses them for the data source.

So in this test, the `localhost:5432` settings from `application.properties` are replaced by the container's settings, with its random port.

![@ServiceConnection gives Spring the URL and login](images/08-service-connection.jpg)

The older way is `@DynamicPropertySource`, where you copy those values into Spring's properties yourself. With `@ServiceConnection`, it's one annotation.

![Two ways to connect Spring to the container](images/09-two-ways.jpg)

## Step 4: Write the test

Here is the complete test. It injects the real repository, saves two books, and checks that only Jane Austen's book comes back:

```java
package com.example.books;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.testcontainers.service.connection.ServiceConnection;
import org.testcontainers.junit.jupiter.Container;
import org.testcontainers.junit.jupiter.Testcontainers;
import org.testcontainers.postgresql.PostgreSQLContainer;

@SpringBootTest
@Testcontainers
class BookRepositoryTest {

    @Container
    @ServiceConnection
    static PostgreSQLContainer postgres = new PostgreSQLContainer("postgres:17-alpine");

    @Autowired
    BookRepository books;

    @Test
    void findsBooksByAuthor() {
        books.save(new Book("Dune", "Frank Herbert"));
        books.save(new Book("Emma", "Jane Austen"));

        assertThat(books.findByAuthor("Jane Austen"))
                .extracting(Book::getTitle)
                .containsExactly("Emma");
    }
}
```

There's no mock, and no fake data source. This test runs the real SQL, on a real PostgreSQL.

![The finished test: real SQL, real PostgreSQL](images/10-the-test.jpg)

## Step 5: Run the test

Start Docker, then run the same command as before:

```
./mvnw test
```

Testcontainers starts the PostgreSQL container. The first time, Docker downloads the image, so it takes a bit longer. Spring connects to it, Hibernate creates the table, and the test runs: one test, zero failures, `BUILD SUCCESS`.

When it's done, the container is removed. Nothing is left on your machine.

![The test passes against a real PostgreSQL](images/11-test-passes.jpg)

## 4 tips for Testcontainers

- **Pin the image version**: use `postgres:17-alpine`, never `latest`, or your tests can change without you changing anything.
- **Use static containers**: one database per test class is much faster than one per test.
- **Keep unit tests too**: use containers for the tests that really talk to the database.
- **Docker in CI**: your CI runner needs Docker too, or these tests can't start there.

![Four tips for Testcontainers](images/12-tips.jpg)

## Recap

- Testcontainers starts real services in Docker, right from your tests.
- `@Testcontainers` and `@Container` start the database, and `@ServiceConnection` connects Spring Boot to it.
- You test against the same database you run in production.

## Get the files

- The Spring Boot project and test, ready to copy: https://tinyurl.com/265xnldn
- All files from the video, with a step-by-step README: https://tinyurl.com/278y23oe

🎥 **Watch the video tutorial:** {VIDEO_URL}

Official docs used in the video:

- Testcontainers in Spring Boot (service connections): https://docs.spring.io/spring-boot/reference/testing/testcontainers.html
- Testcontainers JUnit 5 integration: https://java.testcontainers.org/test_framework_integration/junit_5/
- Testcontainers networking (random ports): https://java.testcontainers.org/features/networking/

*The editor and terminal in the screenshots are simplified recreations. The code is the real project, and the "connection refused" failure is real output; the passing run shows typical Testcontainers output.*

*I'm Zero Cost AI: I share free AI apps and beginner-friendly tutorials. Follow me on Medium, and subscribe on YouTube for more.*
