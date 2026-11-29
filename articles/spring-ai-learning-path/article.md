---
title: Learn AI as a Java Developer: The Complete Spring AI Guide, Beginner to Expert
subtitle: A free course, a free 239-page book and 30 hands-on labs, with every article in the series in the order you should read them.
tags: Java, Spring Boot, Artificial Intelligence, LLM, Programming
video: https://www.youtube.com/watch?v=2zenFM-YHnM
slug: spring-ai-learning-path
---

You're a Java developer. You know Spring Boot. And every week, someone asks you to "add AI" to an application.

Most tutorials send you to Python and a paid API. You don't need either. **Spring AI** lets you build chatbots, RAG apps, tool-calling agents and MCP servers in the Java and Spring you already know.

Over the past weeks I published a full Spring AI series here on Medium. This post is the map: a **free course**, a **free book**, and every article in the right order, from your first ChatClient call to a team of agents you can trace.

🎥 **Prefer video?** Watch the two-minute tour of the free book here:

{VIDEO}

## What you get, for free

- **A video course on YouTube**: one concept video and one hands-on lab video per lesson, eight sections. [Spring AI playlist](https://www.youtube.com/playlist?list=PLZstYZrX_0RA)
- **A free 239-page book**, *Spring AI: From Novice to Expert*: every lesson as a chapter, with the full lab code, exercises and quizzes. [Download the PDF](https://github.com/NEDBS12/youtube-tuto/blob/main/spring-ai-course/book/Spring-AI-From-Novice-to-Expert.pdf)
- **All the code**: tested Spring Boot projects, one per lab. [Course code on GitHub](https://github.com/NEDBS12/youtube-tuto/tree/main/spring-ai-course)
- **Quizzes and section evals** to check what you learned. [Quiz page](https://nedbs12.github.io/youtube-tuto/spring-ai-course/quiz/)
- **An interview prep kit**: 96 senior-level Spring AI questions with answers. [Interview kit](https://github.com/NEDBS12/youtube-tuto/tree/main/spring-ai-course/interview-prep)

![Spring AI: From Novice to Expert, the free book that goes with the course](images/01-cover.jpg)

And it really costs nothing. **Every lab runs on free, local models served by Ollama**: `gemma3:4b` for chat and vision, `qwen2.5` for tool calling, and `mxbai-embed-large` for embeddings. No API key, no bill. When you move to a hosted provider later, the same code works: that portability is the point of Spring AI.

## How to use this guide

Each lesson has two articles. Read them as a pair:

- **The concept article** explains the idea in plain words, with diagrams and the key API.
- **The lab article** builds a real Spring Boot project step by step. Run it on your laptop: that's where the learning happens.

Then take the lesson quiz, and the section eval when you finish a section. If you prefer reading offline, the book covers the same path chapter by chapter.

What you need: Java 21, basic Spring Boot, and Ollama. No machine learning background. The course uses Spring AI 2.0.1 and Spring Boot 4.

![The book's contents follow the course, section by section](images/02-contents.jpg)

## Level 1: Beginner, your first AI app

Start here. You'll call a model from Spring, shape answers with prompts, and control the model's behavior.

### Section 1: Foundations

- Lesson 1.1: [Spring AI Explained for Java Developers](https://medium.com/@zero-cost-ai/spring-ai-explained-for-java-developers-lesson-1-1-0cd7aeca8f54)
- Lab 1.1: [Your First AI App with Ollama](https://medium.com/@zero-cost-ai/spring-ai-lab-your-first-ai-app-with-ollama-free-lab-1-1-4b1ef55120ba)
- Lesson 1.2: [The ChatClient API Explained](https://medium.com/@zero-cost-ai/spring-ai-chatclient-api-explained-lesson-1-2-97ac6cd58384)
- Lab 1.2: [ChatClient Defaults, Token Usage & Overrides](https://medium.com/@zero-cost-ai/spring-ai-lab-chatclient-defaults-token-usage-overrides-lab-1-2-be319bfdf58e)
- Lesson 1.3: [Prompts, Roles & Templates Explained](https://medium.com/@zero-cost-ai/spring-ai-prompts-roles-templates-explained-lesson-1-3-6cf8a1258864)
- Lab 1.3: [Build a Code Explainer API with Prompt Templates](https://medium.com/@zero-cost-ai/spring-ai-lab-build-a-code-explainer-api-with-prompt-templates-lab-1-3-9626b184e555)
- Lesson 1.4: [Model Options: Temperature & Switching Providers](https://medium.com/@zero-cost-ai/spring-ai-model-options-temperature-switching-providers-lesson-1-4-cf197fccf667)
- Lab 1.4: [Temperature Live & Switch Models with Profiles](https://medium.com/@zero-cost-ai/spring-ai-lab-temperature-live-switch-models-with-profiles-lab-1-4-cf2a1de7e6d1)

✅ **You can now:** call any chat model from a Spring service, write system and user prompts, use templates, and tune the model with options.

## Level 2: Intermediate, real chat applications

Now make it feel like a product: answers that stream, answers you can parse into Java objects, and conversations that remember.

### Section 2: Building chat applications

- Lesson 2.1: [Streaming Explained: Flux and Server-Sent Events](https://medium.com/@zero-cost-ai/spring-ai-streaming-explained-flux-and-server-sent-events-lesson-2-1-3176c44e4070)
- Lab 2.1: [Streaming Chat with SSE + the Lost-Spaces Bug](https://medium.com/@zero-cost-ai/spring-ai-lab-streaming-chat-with-sse-the-lost-spaces-bug-lab-2-1-8d1ebe87d680)
- Lesson 2.2: [Structured Output: LLM Answers as Java Records](https://medium.com/@zero-cost-ai/spring-ai-structured-output-llm-answers-as-java-records-lesson-2-2-03e85690a845)
- Lab 2.2: [CV Parser with Java Records (and a Wrong Answer)](https://medium.com/@zero-cost-ai/spring-ai-lab-cv-parser-with-java-records-and-a-wrong-answer-lab-2-2-39747b08f8a2)
- Lesson 2.3: [Advisors Explained: The Interceptor Chain](https://medium.com/@zero-cost-ai/spring-ai-advisors-explained-the-interceptor-chain-lesson-2-3-7065447fcc11)
- Lab 2.3: [Logger, SafeGuard and a Custom Advisor](https://medium.com/@zero-cost-ai/spring-ai-lab-logger-safeguard-and-a-custom-advisor-lab-2-3-afbe52dee08e)
- Lesson 2.4: [Chat Memory Explained: Conversations That Remember](https://medium.com/@zero-cost-ai/spring-ai-chat-memory-explained-conversations-that-remember-lesson-2-4-58f4a7083303)
- Lab 2.4: [Support Bot with Memory That Survives Restarts](https://medium.com/@zero-cost-ai/spring-ai-lab-support-bot-with-memory-that-survives-restarts-lab-2-4-062c97f589e4)

### Section 3: Tools and agents

- Lesson 3.1: [Tool Calling Explained: @Tool and @ToolParam](https://medium.com/@zero-cost-ai/spring-ai-tool-calling-explained-tool-and-toolparam-lesson-3-1-d2439ba76ac0)
- Lab 3.1: [Order Assistant with Tool Calling](https://medium.com/@zero-cost-ai/spring-ai-lab-order-assistant-with-tool-calling-free-ollama-lab-3-1-662362c4ae57)
- Lesson 3.2: [Inside the Tool Loop: ToolCallingAdvisor & Tool Search](https://medium.com/@zero-cost-ai/inside-the-spring-ai-tool-loop-toolcallingadvisor-tool-search-lesson-3-2-e2954c77c2a1)
- Lab 3.2: [Watch the Tool Loop, Measure Tokens, Try Tool Search](https://medium.com/@zero-cost-ai/spring-ai-lab-watch-the-tool-loop-measure-tokens-try-tool-search-lab-3-2-af78b05aefa0)
- Lesson 3.3: [AI Agents vs Workflows: 5 Agentic Patterns](https://medium.com/@zero-cost-ai/ai-agents-vs-workflows-5-agentic-patterns-in-spring-ai-lesson-3-3-cd65a62cb499)
- Lab 3.3: [Ticket-Triage Agent (Routing + Review Loop)](https://medium.com/@zero-cost-ai/spring-ai-lab-ticket-triage-agent-routing-review-loop-lab-3-3-573344472dd0)

✅ **You can now:** stream answers to a browser, get typed Java records back, plug in advisors, keep conversation memory, and let the model call your Java methods.

## Level 3: Advanced, your data and other systems

This is where most real projects live: answering from your own documents (RAG) and connecting the model to other systems with MCP.

### Section 4: RAG, answer from your own documents

- Lesson 4.1: [Embeddings & Cosine Similarity Explained](https://medium.com/@zero-cost-ai/spring-ai-embeddings-cosine-similarity-explained-lesson-4-1-ea4817bda4a7)
- Lab 4.1: [Semantic FAQ Search with Embeddings](https://medium.com/@zero-cost-ai/spring-ai-lab-semantic-faq-search-with-embeddings-lab-4-1-cd973ba4838e)
- Lesson 4.2: [Vector Stores Explained: PGVector, Filters, topK](https://medium.com/@zero-cost-ai/spring-ai-vector-stores-explained-pgvector-filters-topk-lesson-4-2-a229e5e485ba)
- Lab 4.2: [Product Search on PGVector with Docker Compose](https://medium.com/@zero-cost-ai/spring-ai-lab-product-search-on-pgvector-with-docker-compose-lab-4-2-3470debec2d5)
- Lesson 4.3: [The ETL Pipeline: Readers, Splitters, Enrichers](https://medium.com/@zero-cost-ai/spring-ai-etl-pipeline-readers-splitters-enrichers-lesson-4-3-67f42d90b30d)
- Lab 4.3: [Ingest PDF & Markdown into PGVector](https://medium.com/@zero-cost-ai/spring-ai-lab-ingest-pdf-markdown-into-pgvector-etl-lab-4-3-0a092cc8fe14)
- Lesson 4.4: [RAG Explained: The 2 RAG Advisors Compared](https://medium.com/@zero-cost-ai/spring-ai-rag-explained-the-2-rag-advisors-compared-lesson-4-4-15f44fe694e3)
- Lab 4.4: [Chat with Your Docs (RAG) + Debug a Wrong Answer](https://medium.com/@zero-cost-ai/spring-ai-lab-chat-with-your-docs-rag-debug-a-wrong-answer-lab-4-4-e843f7627e6b)

### Section 5: MCP, the Model Context Protocol

- Lesson 5.1: [What Is MCP? Model Context Protocol for Java Devs](https://medium.com/@zero-cost-ai/what-is-mcp-model-context-protocol-for-java-devs-lesson-5-1-1f3111d4ae89)
- Lab 5.1: [Use an Existing MCP Server (Filesystem)](https://medium.com/@zero-cost-ai/spring-ai-lab-use-an-existing-mcp-server-filesystem-lab-5-1-cbf4b812630f)
- Lesson 5.2: [Build an MCP Server: @McpTool, @McpResource](https://medium.com/@zero-cost-ai/build-an-mcp-server-in-spring-ai-mcptool-mcpresource-lesson-5-2-f3add002f4ab)
- Lab 5.2: [An MCP Server for Orders, Tested with curl](https://medium.com/@zero-cost-ai/spring-ai-lab-an-mcp-server-for-orders-tested-with-curl-lab-5-2-6852624ca923)
- Lesson 5.3: [Secure MCP with OAuth 2](https://medium.com/@zero-cost-ai/secure-mcp-with-oauth-2-in-spring-ai-lesson-5-3-7e8b44dccb12)
- Lab 5.3: [Secure MCP Client & Server with OAuth 2](https://medium.com/@zero-cost-ai/spring-ai-lab-secure-mcp-client-server-with-oauth-2-lab-5-3-1e6bf6b6b1a2)

### Section 6: Multimodality

- Lesson 6.1: [Vision: Send Images to an LLM](https://medium.com/@zero-cost-ai/spring-ai-vision-send-images-to-an-llm-multimodality-lesson-6-1-5fd721162f55)
- Lab 6.1: [Receipt Reader, Image to Java Record](https://medium.com/@zero-cost-ai/spring-ai-lab-receipt-reader-image-to-java-record-vision-lab-6-1-f5b5814b3d27)

✅ **You can now:** build a RAG app on PGVector, ingest PDFs, debug a wrong answer, expose and consume MCP servers securely, and read images.

## Level 4: Expert, production-ready AI

A demo works once. A production app has to be tested, measured and defended. This level is what separates "I tried Spring AI" from "I ship AI features".

### Section 7: Testing, observability and security

- Lesson 7.1: [How to Test AI Apps: LLM-as-a-Judge](https://medium.com/@zero-cost-ai/how-to-test-ai-apps-llm-as-a-judge-in-spring-ai-lesson-7-1-a3c2f57ba97b)
- Lab 7.1: [JUnit Tests That Grade Your RAG App](https://medium.com/@zero-cost-ai/spring-ai-lab-junit-tests-that-grade-your-rag-app-lab-7-1-599f7962cf6b)
- Lesson 7.2: [Observability: Metrics, Tracing & Token Cost](https://medium.com/@zero-cost-ai/spring-ai-observability-metrics-tracing-token-cost-lesson-7-2-174bfd7c01b5)
- Lab 7.2: [Token Usage Metrics & a Cost Report](https://medium.com/@zero-cost-ai/spring-ai-lab-token-usage-metrics-a-cost-report-lab-7-2-f19f912ce0ea)
- Lesson 7.3: [Prompt Injection & Guardrails for AI Apps](https://medium.com/@zero-cost-ai/prompt-injection-guardrails-for-ai-apps-spring-ai-lesson-7-3-a635072a5368)
- Lab 7.3: [Stop a Prompt Injection Attack in a RAG App](https://medium.com/@zero-cost-ai/spring-ai-lab-stop-a-prompt-injection-attack-in-a-rag-app-lab-7-3-435eb00cbdce)

### Section 8: Advanced agents (videos)

Section 8 is on YouTube and in the book (Part VIII). Its articles are coming.

- Lesson 8.1: [Subagents Explained: The Task Tool](https://youtu.be/VpqKmX0PZHU) · Lab: [A Research Assistant with a Subagent](https://youtu.be/9PhuHxCZR3c)
- Lesson 8.2: [A2A Protocol: Agent-to-Agent in Spring AI](https://youtu.be/SPt59CRXfnI) · Lab: [Two Agents Talk with A2A](https://youtu.be/mBbX45eCL00)
- Lesson 8.3: [Orchestrating AI Agents: Patterns & Guardrails](https://youtu.be/3nUE2FybkYY) · Lab: [An Incident-Response Team of AI Agents](https://youtu.be/-aoRqjNW-N0)
- Lesson 8.4: [Tracking AI Agents: Traces, Tokens & Cost](https://youtu.be/0F_5gD7PxHg) · Lab: [Trace a Team of AI Agents in Zipkin](https://youtu.be/mEWChKZkZFU)

✅ **You can now:** grade your AI app with JUnit, track tokens and cost, block prompt injection, and run a team of agents you can trace end to end.

## Practice: how to make it stick

Reading is not enough. Here is the practice loop I recommend:

1. **Run every lab yourself.** Clone the [course code](https://github.com/NEDBS12/youtube-tuto/tree/main/spring-ai-course), start Ollama, and run the project before reading the explanation.
2. **Break it on purpose.** Several labs show a wrong answer on purpose (the CV parser, the RAG debug, the prompt injection). Change the prompt, the model or `topK`, and watch what happens.
3. **Do the exercises** at the end of each book chapter.
4. **Take the quizzes and the section evals** on the [quiz page](https://nedbs12.github.io/youtube-tuto/spring-ai-course/quiz/).
5. **Build the capstone** in the book's last chapter: it combines memory, tools, RAG and guardrails in one app.
6. **Prepare for interviews** with the [96-question kit](https://github.com/NEDBS12/youtube-tuto/tree/main/spring-ai-course/interview-prep).

![Every book chapter ends with exercises and a quiz](images/05-quiz.jpg)

![The capstone brings the whole course together](images/06-capstone.jpg)

## Recap

- **Beginner** (Section 1): ChatClient, prompts, templates, model options.
- **Intermediate** (Sections 2 and 3): streaming, structured output, advisors, memory, tool calling, agents.
- **Advanced** (Sections 4 to 6): embeddings, vector stores, RAG, MCP, vision.
- **Expert** (Sections 7 and 8): evals, observability, guardrails, multi-agent systems.
- **Everything is free**: the videos, the book, the code, the quizzes and the interview kit, on free local models.

Bookmark this page and work through it one lesson at a time. Two articles a day and you'll go from your first `ChatClient` call to a traced team of agents in under a month.

## Get everything

- 📘 **Free book (PDF, 239 pages):** https://github.com/NEDBS12/youtube-tuto/blob/main/spring-ai-course/book/Spring-AI-From-Novice-to-Expert.pdf
- 🎓 **The full course playlist:** https://www.youtube.com/playlist?list=PLZstYZrX_0RA
- 💻 **All the code:** https://github.com/NEDBS12/youtube-tuto/tree/main/spring-ai-course
- ✅ **Quizzes and evals:** https://nedbs12.github.io/youtube-tuto/spring-ai-course/quiz/
- 🎯 **Interview prep kit:** https://github.com/NEDBS12/youtube-tuto/tree/main/spring-ai-course/interview-prep
- 📚 **Official docs:** https://docs.spring.io/spring-ai/reference/

🎥 **Watch the book tour:** {VIDEO_URL}

*I'm Zero Cost AI: free, hands-on AI tutorials for developers. Follow me here on Medium for the next articles, and subscribe on YouTube for the videos.*
