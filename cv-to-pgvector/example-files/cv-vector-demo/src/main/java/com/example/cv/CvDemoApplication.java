package com.example.cv;

import org.springframework.ai.document.Document;
import org.springframework.ai.vectorstore.SearchRequest;
import org.springframework.ai.vectorstore.VectorStore;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import org.springframework.core.io.ClassPathResource;

@SpringBootApplication
public class CvDemoApplication {

    public static void main(String[] args) {
        SpringApplication.run(CvDemoApplication.class, args);
    }

    @Bean
    CommandLineRunner demo(CvVectorStoreService cvService, VectorStore vectorStore) {
        return args -> {
            int count = cvService.replaceCv(new ClassPathResource("sample-cv.pdf"));
            System.out.println("Chunks saved: " + count);

            String question = args.length > 0 ? String.join(" ", args) : "Does this person help young people learn?";
            System.out.println("Question: " + question);
            for (Document d : vectorStore.similaritySearch(
                    SearchRequest.builder().query(question).topK(4).build())) {
                String text = d.getText().replaceAll("\\s+", " ");
                System.out.printf("%.3f  %s...%n", d.getScore(), text.substring(0, Math.min(70, text.length())));
            }
        };
    }
}
