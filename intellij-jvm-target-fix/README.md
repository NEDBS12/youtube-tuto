# Fix IntelliJ "configured for JVM target 5": keep Java 27

Files from the Zero Cost AI video **"Fix IntelliJ 'JVM Target 5' Error (Keep Java 27, Spring Boot)"**.

IntelliJ says `java: Cannot compile module '...' configured for JVM target 5: the specified fallback SDK version 25 does not support the required jvm target 5`, but `./mvnw compile` works.
The cause: your IntelliJ release doesn't know Java 27 yet (support arrived in IntelliJ IDEA 2026.2) and no JDK is registered in it, so it falls back to target 5 and its own Java 25 runtime.
This folder has a small Spring Boot demo on Java 27 and a checklist with both fixes.

## Use it

| File | What it does |
|---|---|
| [`example-files/demo-app/pom.xml`](example-files/demo-app/pom.xml) | Spring Boot 4.2.1 project with `java.version` 27 |
| [`example-files/demo-app/src/main/java/com/example/demo/DemoApplication.java`](example-files/demo-app/src/main/java/com/example/demo/DemoApplication.java) | Prints the Java version it runs on |
| [`example-files/demo-app/FIX-CHECKLIST.md`](example-files/demo-app/FIX-CHECKLIST.md) | The diagnosis steps and both fixes |

1. Check that Maven is fine: in `example-files/demo-app`, run `./mvnw compile` (`mvnw.cmd compile` in Windows cmd). You should see `BUILD SUCCESS`.
2. Fix A (recommended): update IntelliJ to 2026.2 or newer, add your JDK 27 in **File > Project Structure > SDKs**, set the project SDK and language level to 27, reload Maven, then rebuild.
3. Fix B (no update): register JDK 27 as the project SDK, then tick **Settings > Build, Execution, Deployment > Build Tools > Maven > Runner > Delegate IDE build/run actions to Maven**.
4. Test: `./mvnw spring-boot:run` prints `Running on Java 27`.

- You need JDK 27 installed (`java -version`).
- If you can't update your tools, Java 25 (the current LTS) works too: set `<java.version>25</java.version>`.

## Files in this folder

- `intellij-jvm-target-fix.mp4`: the video
- `intellij-jvm-target-fix.srt`: subtitles
- `script.json`: the video script (made with the claude-expert-video skill)
- `example-files/demo-app/`: the demo project (no secrets)

## Learn more

- [Supported Java versions (IntelliJ IDEA)](https://www.jetbrains.com/help/idea/supported-java-versions.html)
- [SDKs (IntelliJ IDEA)](https://www.jetbrains.com/help/idea/sdk.html)
- [Delegate build and run actions to Maven](https://www.jetbrains.com/help/idea/delegate-build-and-run-actions-to-maven.html)
