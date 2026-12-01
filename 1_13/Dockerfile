FROM ubuntu:24.04
WORKDIR /app
RUN apt update
RUN apt-get install -y ca-certificates
RUN apt install -y golang-go
COPY . . 
RUN go build
RUN go test ./... 
EXPOSE 8080
ENTRYPOINT ./server

