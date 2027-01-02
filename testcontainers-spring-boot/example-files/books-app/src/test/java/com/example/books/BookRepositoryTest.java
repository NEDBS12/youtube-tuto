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
