FROM python:3.12-slim

WORKDIR /muliarchuk

COPY muliarchuk/translator_docker.py /muliarchuk/translator_docker.py

RUN pip install --no-cache-dir googletrans==3.1.0a0

CMD ["python", "/muliarchuk/translator_docker.py"]
