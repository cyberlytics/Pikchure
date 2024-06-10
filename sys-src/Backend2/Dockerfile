FROM python:3.11-slim
WORKDIR /app
# COPY requirements.txt requirements.txt
COPY . .
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y git \
    && python3 -m pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD /bin/bash -c "flask run --host=0.0.0.0"
