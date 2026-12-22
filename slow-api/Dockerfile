FROM golang:1.25-alpine AS build
WORKDIR /src
COPY main.go .
RUN CGO_ENABLED=0 go build -o /slow-api main.go
FROM scratch
COPY --from=build /slow-api /slow-api
ENTRYPOINT ["/slow-api"]
