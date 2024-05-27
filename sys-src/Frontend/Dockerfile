FROM alpine:latest

WORKDIR /app

COPY . .

RUN apk update \
    && apk upgrade \
    && apk add --update npm \
    && npm install \
    && npm install @rollup/plugin-replace

CMD ["/bin/sh", "-c", "npm run dev"]
