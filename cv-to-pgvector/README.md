# How a CV becomes searchable by meaning: Spring AI + pgvector

Files from the Zero Cost AI video **"Spring AI + pgvector for Beginners: Save a CV as Vectors"**.

A small Spring Boot app reads a PDF CV, splits it into chunks, turns each chunk into 1,024 numbers with the free `bge-m3` model, and saves everything in PostgreSQL with pgvector. Then you ask it a question and it finds the closest chunk by meaning.

## Try it

You need JDK 27, Docker and [Ollama](https://ollama.com).

1. Download the embedding model: `ollama pull bge-m3`
2. In `example-files/cv-vector-demo`, start the database: `docker compose up -d`
3. Run the app: `./mvnw spring-boot:run` (`mvnw.cmd spring-boot:run` in Windows cmd)
4. Ask your own question: `./mvnw spring-boot:run -Dspring-boot.run.arguments="'Who has worked with event streaming?'"`

With the question "Does this person help young people learn?", the chunk about teaching teenagers comes first (score about 0.55).

| File | What it does |
|---|---|
| [`CvVectorStoreService.java`](example-files/cv-vector-demo/src/main/java/com/example/cv/CvVectorStoreService.java) | Reads, splits, labels and saves the CV |
| [`CvDemoApplication.java`](example-files/cv-vector-demo/src/main/java/com/example/cv/CvDemoApplication.java) | Saves the sample CV, then searches it |
| [`application.yaml`](example-files/cv-vector-demo/src/main/resources/application.yaml) | Model, database and vector size settings |
| [`compose.yaml`](example-files/cv-vector-demo/compose.yaml) | PostgreSQL with pgvector, on port 5544 |
| [`sample-cv.pdf`](example-files/cv-vector-demo/src/main/resources/sample-cv.pdf) | A fictional CV |

- Using another embedding model? Change `dimensions` to match it, and save your documents again.
- The database password is for this local demo only.

## Files in this folder

- `cv-to-pgvector.pptx`: the slides, editable, with the narration in the speaker notes
- `cv-to-pgvector.mp4`: the video
- `cv-to-pgvector.srt`: subtitles
- `script.json`, `slides/`: the video script and diagrams
- `example-files/cv-vector-demo/`: the demo project

## Learn more

- [pgvector](https://github.com/pgvector/pgvector)
- [Spring AI: PGvector](https://docs.spring.io/spring-ai/reference/integrations/vector-stores/pgvector.html)
- [Spring AI: ETL pipeline](https://docs.spring.io/spring-ai/reference/rag/etl/index.html)
- [bge-m3 on Ollama](https://ollama.com/library/bge-m3)
