package com.example.cv;

import org.springframework.ai.document.Document;
import org.springframework.ai.reader.tika.TikaDocumentReader;
import org.springframework.ai.transformer.splitter.TokenTextSplitter;
import org.springframework.ai.vectorstore.VectorStore;
import org.springframework.core.io.Resource;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class CvVectorStoreService {

    private final VectorStore vectorStore;
    private final TokenTextSplitter splitter = TokenTextSplitter.builder()
            .withChunkSize(300)
            //Overlap means each chunk starts by repeating the end of the previous one.
            //without overlap, a sentence can be cut in two
            .withChunkOverlap(50)
            .build();

    public CvVectorStoreService(VectorStore vectorStore) {
        this.vectorStore = vectorStore;
    }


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

}
