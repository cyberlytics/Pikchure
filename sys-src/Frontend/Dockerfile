FROM alpine:latest

WORKDIR /app

COPY . .

RUN apk update \
    && apk upgrade \
    && apk add --update npm \
    && npm install

CMD ["/bin/sh", "-c", "npm run dev"]
