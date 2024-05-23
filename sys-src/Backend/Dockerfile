FROM python:3.11-alpine 
WORKDIR /app
COPY requirements.txt requirements.txt 
RUN apk update \
    && apk upgrade \
    && python3 -m pip install --no-cache-dir -r requirements.txt
EXPOSE 8000
CMD /bin/ash -c "python3 manage.py makemigrations && python3 manage.py migrate && python3 -u manage.py runserver 0.0.0.0:8000"