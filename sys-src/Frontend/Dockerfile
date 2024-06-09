From node:22-alpine

WORKDIR /app

COPY . .

RUN apk update \
    && apk upgrade \
    && apk add --update python3 \
    && apk add --update npm \
    build-base \
	cairo-dev \
	libpng-dev \
	g++ \
	pango-dev \
    && npm install \
    && npm install @rollup/plugin-replace

CMD ["/bin/sh", "-c", "npm run dev"]
