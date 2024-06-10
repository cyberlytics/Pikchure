FROM python:3.11-alpine 
WORKDIR /app
# COPY requirements.txt requirements.txt 
COPY . .
RUN apk update \
    && apk upgrade \
    && python3 -m pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD /bin/ash -c "flask run --host=0.0.0.0"