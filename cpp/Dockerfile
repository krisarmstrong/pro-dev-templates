FROM debian:bullseye
RUN apt-get update && apt-get install -y build-essential cmake
WORKDIR /app
COPY . .
RUN cmake -S . -B build && cmake --build build
CMD ["./build/app"]
