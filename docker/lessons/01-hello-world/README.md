# Lesson 01: Hello World Python

Docs: [Write your first Dockerfile](https://docs.docker.com/learn/content/write-your-first-dockerfile/) ·
[What is a container?](https://docs.docker.com/learn/content/what-is-a-container/)

## What I learned

- **Image vs. container.** An *image* is a read-only package with the app, Python and the system
  libraries it needs. A *container* is a running (or stopped) instance of an image. One image can
  start many containers.
- **A container lives as long as its main process.** `app.py` prints a few lines and ends, so the
  container stops with `Exited (0)`. It still exists until it is removed.
- **The build context.** The `.` in `docker build -t hello-python .` is the folder Docker can copy
  files from. `COPY` cannot reach files outside it.
- **Containers run Linux.** The script prints `Operating system: Linux` on my Mac, because Docker
  Desktop runs containers inside a small Linux virtual machine.
- **Each container has its own hostname.** By default it is the short container ID, so every run
  prints a different one.

## Dockerfile

| Instruction                   | What it does                                                  |
|-------------------------------|---------------------------------------------------------------|
| `FROM python:3.13-slim`       | Starts from a small official Python image                     |
| `WORKDIR /app`                | Creates `/app` and makes it the current folder in the image   |
| `COPY app.py .`               | Copies `app.py` from the build context into `/app`            |
| `CMD ["python", "app.py"]`    | The default command when a container starts, not during build |

## Commands

| Command                             | What it does                                           |
|-------------------------------------|--------------------------------------------------------|
| `docker build -t hello-python .`    | Builds an image from the `Dockerfile` and names it     |
| `docker run --rm hello-python`      | Runs a container and removes it when it stops          |
| `docker run hello-python`           | Same, but the stopped container is kept                |
| `docker ps -a`                      | Lists all containers, including stopped ones           |
| `docker images hello-python`        | Shows the image and its size                           |

Run these from this folder. Output (the hostname changes on every run):

```text
Hello, World from Docker!
Python version: 3.13.18
Operating system: Linux
Hostname: 75747b392b57
```

## Gotchas

- **Changing `app.py` needs a rebuild.** The file is copied into the image at build time, so an
  old image keeps running the old code.
- **Without `--rm`, stopped containers pile up.** Each `docker run` creates a new one, visible
  only with `docker ps -a`.

## Java comparison

| Docker              | Java world                                             |
|---------------------|--------------------------------------------------------|
| Image               | A class, or a fat JAR that also bundles the JRE and OS libraries |
| Container           | An object: one instance created from the class         |
| `Dockerfile`        | The build recipe, like `pom.xml`                       |
| `CMD`               | `Main-Class` in the JAR manifest                       |
