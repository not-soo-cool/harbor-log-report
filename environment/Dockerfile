FROM python:3.12-slim@sha256:6c4dd321d176d61ea848dc8c73a4f7dbae8f70e0ee48bb411ea2f045b599fa8e

RUN pip install \
    pytest==8.4.1 \
    pytest-json-report

WORKDIR /app

COPY access.log /app/access.log
