---
title: Fix IntelliJ "Configured for JVM Target 5" (and Keep Java 27)
subtitle: Why IntelliJ fails when Maven builds your Spring Boot project fine, and two ways to fix it.
tags: Java, Intellij Idea, Spring Boot, Programming, Software Development
video: https://www.youtube.com/watch?v=0n0c0V1G110
slug: intellij-jvm-target-fix
---

You open your Spring Boot project in IntelliJ, click Build, and get this:

```
java: Cannot compile module 'demo' configured for JVM target 5:
the specified fallback SDK version 25 does not support the required jvm target 5.
```

The strange part? The same project builds perfectly from the terminal.

In this article, you'll learn what this error really means, why it happens, and two ways to fix it, while keeping Java 27.

🎥 **Prefer video?** Watch the full tutorial here:

{VIDEO}

## What the error really says

Let's read the error piece by piece.

- **JVM target**: the Java version your compiled classes are built for.
- **Target 5**: a very old default. You never asked for it. IntelliJ uses it when it couldn't read the version from your project.
- **Fallback SDK 25**: IntelliJ found no JDK for the project, so it fell back to the Java 25 runtime it ships with.
- A modern Java compiler can't build for Java 5 anymore. So the build stops.

![The error, piece by piece](images/01-error-explained.jpg)

## Why IntelliJ gets it wrong

1. Your `pom.xml` asks for Java 27.
2. When IntelliJ imports the Maven project, it translates that number into its own settings. But an IntelliJ release that is older than your Java version doesn't know it.
3. On top of that, no JDK is registered in IntelliJ. So it falls back to target 5, and its own Java 25.

The key point: **Maven itself is fine. The problem is only inside IntelliJ.**

![Why IntelliJ falls back to target 5](images/02-cause.jpg)

## Two ways to fix it

Both fixes keep Java 27.

- **Fix A: update IntelliJ (recommended).** Java 27 support arrived in IntelliJ IDEA 2026.2. Then you register your JDK and reload Maven. You get full editor support for Java 27.
- **Fix B: let Maven build.** For when you can't update right now. IntelliJ hands build and run to Maven. It works, but the editor may still underline the newest Java features.

![Fix A or Fix B](images/03-two-fixes.jpg)

## Our example: a Spring Boot app on Java 27

Our example is a small Spring Boot app, set to Java 27. Here's the `pom.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-parent</artifactId>
    <version>4.2.1</version>
  </parent>
  <groupId>com.example</groupId>
  <artifactId>demo</artifactId>
  <version>0.0.1-SNAPSHOT</version>
  <properties>
    <java.version>27</java.version>
  </properties>
  <dependencies>
    <dependency>
      <groupId>org.springframework.boot</groupId>
      <artifactId>spring-boot-starter</artifactId>
    </dependency>
  </dependencies>
</project>
```

And the app prints the Java version it runs on:

```java
package com.example.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication {
    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);
        System.out.println("Running on Java " + Runtime.version().feature());
    }
}
```

I click **Build > Build Project** in IntelliJ, and here's the error.

![IntelliJ refuses to build the Java 27 project](images/04-intellij-error.jpg)

## Step 1: Read the error, and check it with Claude Code

I start Claude Code in the project folder, and paste the error. Claude doesn't guess:

- It reads the `pom.xml`.
- It runs `java -version` to check which Java is installed: JDK 27.
- It builds the project with Maven, from the terminal: `./mvnw compile`.

Build success. That's the most useful clue: **the code and Maven are fine. The problem is IntelliJ's configuration.**

![Claude Code checks the pom, the JDK and the Maven build](images/05-claude-diagnosis.jpg)

## Step 2: Find the exact cause

I write the checks down in a checklist as I go:

```
## 1. Check the cause
- pom.xml: java.version = 27
- Terminal: java -version  (JDK 27 installed?)
- Terminal: ./mvnw compile  (BUILD SUCCESS = Maven is fine)
- IntelliJ: Help > About (Java 27 needs 2026.2 or newer)
```

If Maven says build success, you know the problem is in IntelliJ. Then check your IntelliJ version under **Help > About**.

Each IntelliJ release knows the Java versions that existed when it came out:

- **Java 26**: first supported in IntelliJ IDEA 2026.1
- **Java 27**: first supported in IntelliJ IDEA 2026.2

My IntelliJ was 2025.3. So it simply didn't know Java 27. That's the whole mystery.

![Which IntelliJ version supports Java 26 and 27](images/06-java-support.jpg)

## Step 3: Fix A, update IntelliJ (recommended)

```
## 2. Fix A: update IntelliJ (recommended)
- Help > Check for Updates
- File > Project Structure > SDKs > + > Add JDK from disk: your JDK 27
- Project > SDK: 27, Language level: 27
- Maven tool window > Reload All Maven Projects
- Build > Rebuild Project
```

1. Go to **Help > Check for Updates**, and install a version that supports Java 27.
2. Register your JDK: open **File > Project Structure > SDKs**, click **+**, then **Add JDK from disk**, and pick your JDK 27 folder (on Windows, for example, under `C:\Program Files\Eclipse Adoptium\`).

This matters. Without a registered JDK, IntelliJ falls back to its own runtime. That's where the "fallback SDK" in the error came from.

![Register JDK 27 in Project Structure > SDKs](images/07-add-jdk.jpg)

3. On the **Project** page, set the SDK to 27, and the language level to 27.
4. Reload the Maven project, so IntelliJ reads `java.version` again, and rebuild.

![Reload Maven so IntelliJ re-reads the pom](images/08-reload-maven.jpg)

## Step 4: Fix B, let Maven do the build

Use this when you can't update IntelliJ right now.

```
## 3. Fix B: keep your IntelliJ, build with Maven
- Register JDK 27 and set it as the Project SDK (as above)
- Settings > Build Tools > Maven > Runner:
  tick "Delegate IDE build/run actions to Maven"
- Build > Rebuild Project
```

1. You still register JDK 27, and set it as the project SDK, just like before.
2. Open **Settings > Build, Execution, Deployment > Build Tools > Maven > Runner**, and tick **Delegate IDE build/run actions to Maven**.

Now, when you click Build or Run, IntelliJ hands the work to Maven. And we already know Maven builds this project.

![Delegate IDE build and run actions to Maven](images/09-delegate-maven.jpg)

## Step 5: Test it

In IntelliJ, rebuild the project. This time, no error.

![The rebuild completes without the error](images/10-rebuild-ok.jpg)

Check it from the terminal too:

```
./mvnw compile
./mvnw spring-boot:run
```

Maven compiles for release 27, and the app prints: `Running on Java 27`. No downgrade needed.

![The app runs on Java 27](images/11-running-java-27.jpg)

## 4 tips to avoid this error

- **Test with Maven first.** When the IDE fails, run `./mvnw compile` in the terminal. It tells you right away if the problem is your code, or your IDE.
- **Match your IDE and Java.** When you move to a brand-new Java version, update IntelliJ too.
- **Always register a JDK.** So IntelliJ never uses its fallback runtime.
- **Stuck on an older IDE?** Java 25 is the current long-term support release, and every recent tool supports it.

![Four tips to avoid the error](images/12-tips.jpg)

## Recap

- JVM target 5 means IntelliJ couldn't read your project's Java version.
- If Maven builds it from the terminal, the problem is the IDE, not your code.
- The fix: update IntelliJ and register JDK 27. Or, delegate the build to Maven.

## Get the files

- Demo project and fix checklist, ready to copy: https://tinyurl.com/22zvub6p
- All files from the video, with a step-by-step README: https://tinyurl.com/225873q8

🎥 **Watch the video tutorial:** {VIDEO_URL}

Official docs used in the video:

- Supported Java versions in IntelliJ IDEA: https://www.jetbrains.com/help/idea/supported-java-versions.html
- SDKs (add a JDK): https://www.jetbrains.com/help/idea/sdk.html
- Delegate build and run actions to Maven: https://www.jetbrains.com/help/idea/delegate-build-and-run-actions-to-maven.html

*The IntelliJ dialogs and the Claude Code session in the screenshots are simplified recreations; the demo project and the Maven results are real.*

*I'm Zero Cost AI: I share free AI apps and beginner-friendly tutorials. Follow me on Medium, and subscribe on YouTube for more.*
