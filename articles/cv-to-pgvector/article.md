---
title: What Is pgvector? How a CV Becomes Searchable by Meaning
subtitle: Follow one CV from a PDF file to PostgreSQL with Spring AI, and understand chunks, embeddings and vector search.
tags: Artificial Intelligence, Java, Spring Boot, Postgresql, Programming
video: https://www.youtube.com/watch?v=U-P2FMTjJeU
slug: cv-to-pgvector
---

Imagine you give a CV to an AI app, and ask: *does this person help young people learn?*

The CV never says "young people". It says: "I teach programming to teenagers". And yet, the app finds it.

In this article, you'll learn how that works. We'll follow one CV, from a PDF file to a database with **pgvector**. You don't need any AI knowledge.

🎥 **Prefer video?** Watch the full tutorial here:

{VIDEO}

## The problem: same idea, different words

A normal search compares letters. If you search for "young people" and the CV says "teenagers", you get nothing. The words are different.

What we want is a search that compares **meaning**. "Young people" and "teenagers" mean almost the same thing, so it should match.

![Search by words or search by meaning](images/01-same-idea.jpg)

## What is pgvector? (and the two tools around it)

**pgvector** is an extension for PostgreSQL, a very popular database. It teaches PostgreSQL to store lists of numbers, and to compare them.

Why lists of numbers? Because that's how we'll represent meaning. We need three tools, with one job each:

- **Spring AI**: a library for Java developers. It gives your Spring Boot app ready-made parts to work with AI.
- **An embedding model**: an AI model that reads text and answers with a list of numbers. Ours is `bge-m3`, and it runs free on your own computer, with Ollama.
- **pgvector**: stores those lists in PostgreSQL and compares them.

![Three tools, one job each](images/02-three-tools.jpg)

## The big picture: 4 stages

1. **Read** the PDF.
2. **Split** the text into small pieces.
3. **Embed**: turn each piece into numbers.
4. **Save** everything in the database.

Keep this picture in mind. We'll now take the stages one by one.

![From PDF to database in 4 stages](images/03-big-picture.jpg)

## Stage 1: Read the CV

A PDF is made for the eyes, with fonts and positions. We only want the words.

Spring AI has a reader for that, based on a tool called Apache Tika. It opens PDF, Word, and many other formats:

```java
new TikaDocumentReader(file).read()
```

The result is a **Document**. That's Spring AI's word for a piece of text, plus some information about it.

![Stage 1: get the plain text](images/04-read.jpg)

## Stage 2: Split it into chunks

Next, we cut the text into pieces, called **chunks**.

Why not keep the CV whole? Because one list of numbers for a whole CV mixes everything: jobs, studies, hobbies. Small pieces keep each idea clear.

```java
TokenTextSplitter.builder()
        .withChunkSize(300)
        .withChunkOverlap(50)
        .build();
```

- **Token**: a small piece of text, often a short word, or part of a longer one.
- **Chunk size**: at most 300 tokens. The splitter tries to cut at the end of a sentence or a line, not in the middle.
- **Overlap**: 50 tokens are repeated from one chunk to the next.

![Stage 2: cut the text into chunks](images/05-split.jpg)

### What really happened to our CV

Our sample CV became three chunks. Look at the yellow text: the end of chunk 1 appears again at the start of chunk 2, and the end of chunk 2 starts chunk 3.

It's like a TV series that begins with "previously on…". If a cut falls in a bad place, the next chunk still has some context.

![The three real chunks, with the overlap in yellow](images/06-real-chunks.jpg)

## Stage 3: Turn meaning into numbers

This is the clever part. Each chunk goes to the embedding model, and comes back as a list of numbers. That list is called a **vector**, or an **embedding**.

With `bge-m3`, it always has 1,024 numbers. Here's the start of the real one for chunk 1:

```
[-0.056511246, -0.036794964, -0.037676975, ... 1,021 more]
```

You can't read these numbers yourself, and you don't need to. Think of them as **an address on a map of meanings**.

![Stage 3: each chunk becomes a vector](images/07-numbers.jpg)

### The map of meanings

Here's that map, simplified to two dimensions. Texts with a close meaning get addresses close to each other:

- "Helps young people learn" is next to "teach programming to teenagers".
- "Event streaming" is near Kafka, a tool for sending messages between programs.
- "Trail running" is somewhere else.

So searching by meaning becomes simple: put the question on the map, and take its nearest neighbours.

![Close meaning means close on the map](images/08-map.jpg)

## Stage 4: Save it in pgvector

Spring AI creates a table called `vector_store`. Each chunk is one row, with four columns:

- **id**: identifies the row.
- **content**: the chunk's text.
- **metadata**: extra labels. We add `type: cv`, so we can find the CV rows later.
- **embedding**: the 1,024 numbers, in a column of type `vector`.

That `vector` type doesn't exist in plain PostgreSQL. It comes from pgvector.

![Stage 4: one chunk is one row](images/09-one-row.jpg)

The settings are in `application.yaml`:

```yaml
  ai:
    ollama:
      base-url: http://localhost:11434
      embedding:
        model: bge-m3
    vectorstore:
      pgvector:
        initialize-schema: true   # creates the vector_store table
        dimensions: 1024          # must match the bge-m3 vector size
```

## The whole thing in Java

You already understand every line of this method:

```java
public int replaceCv(Resource file) {
    List<Document> chunks = splitter.apply(new TikaDocumentReader(file).read());
    if (chunks.isEmpty()) {
        throw new IllegalArgumentException("No text found in this CV");
    }
    chunks.forEach(c -> c.getMetadata().put("type", "cv"));
    vectorStore.delete("type == 'cv'");   // one CV at a time: remove the old one
    vectorStore.add(chunks);              // embeds with bge-m3, then stores
    return chunks.size();
}
```

1. **Read** the file and **split** it.
2. If there's no text, **stop** with an error, before touching the old CV.
3. **Label** each chunk with `cv`.
4. **Delete** the old CV, because this app keeps one CV at a time.
5. **Add** the chunks. This one line does two stages: it calls the embedding model, then saves the rows.

![The Java method, shortened](images/10-java.jpg)

## Try it yourself

You need JDK 27, Docker and Ollama. In the demo project folder (link at the end), run:

```
ollama pull bge-m3
docker compose up -d
./mvnw spring-boot:run
```

On Windows cmd, use `mvnw.cmd` instead of `./mvnw`.

The app saves the sample CV, then asks: "Does this person help young people learn?" The question also becomes a vector. pgvector compares it with the three chunks, and each one gets a score. Higher means closer in meaning.

- **0.554**: chunk 3, the one about teaching programming to teenagers
- **0.424**: chunk 1, the profile, bank and retail jobs
- **0.416**: chunk 2, the logistics job and projects

The right chunk comes first, clearly ahead. The sentence says "teenagers", not "young people". The meaning was enough.

![The right chunk wins, by meaning](images/11-test.jpg)

## 4 beginner mistakes

- **Wrong dimensions.** The `dimensions` in your settings must match your model. For `bge-m3`, that's 1,024.
- **Switching models later.** Each model has its own map, so you must save your documents again.
- **Model not downloaded.** Run `ollama pull bge-m3` first.
- **Scanned CVs.** If the PDF is only a picture, there may be no text to read.

![Four mistakes to avoid](images/12-mistakes.jpg)

## Recap

- **Split**: a CV becomes small chunks, with a little overlap.
- **Embed**: each chunk becomes a vector, an address on the map of meanings.
- **Save**: pgvector keeps the text and its vector in PostgreSQL, and finds the nearest ones when you ask a question.

## Get the files

- Demo project and sample CV, ready to run: https://tinyurl.com/2dmmgdqb
- All files from the video, with the PowerPoint slides and a README: https://tinyurl.com/2yv4kaoy

🎥 **Watch the video tutorial:** {VIDEO_URL}

Official docs:

- pgvector: https://github.com/pgvector/pgvector
- Spring AI, PGvector: https://docs.spring.io/spring-ai/reference/integrations/vector-stores/pgvector.html
- Spring AI, ETL pipeline: https://docs.spring.io/spring-ai/reference/rag/etl/index.html
- bge-m3 on Ollama: https://ollama.com/library/bge-m3

*The CV is fictional and the map is a simplified drawing; the chunks, numbers and scores come from a real run of the demo project.*

*I'm Zero Cost AI: I share free AI apps and beginner-friendly tutorials. Follow me on Medium, and subscribe on YouTube for more.*
