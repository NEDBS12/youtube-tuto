# Fix: "configured for JVM target 5"

## 1. Check the cause
- pom.xml: java.version = 27
- Terminal: java -version  (JDK 27 installed?)
- Terminal: ./mvnw compile  (BUILD SUCCESS = Maven is fine)
- IntelliJ: Help > About (Java 27 needs 2026.2 or newer)

## 2. Fix A: update IntelliJ (recommended)
- Help > Check for Updates
- File > Project Structure > SDKs > + > Add JDK from disk: your JDK 27
- Project > SDK: 27, Language level: 27
- Maven tool window > Reload All Maven Projects
- Build > Rebuild Project

## 3. Fix B: keep your IntelliJ, build with Maven
- Register JDK 27 and set it as the Project SDK (as above)
- Settings > Build Tools > Maven > Runner:
  tick "Delegate IDE build/run actions to Maven"
- Build > Rebuild Project
