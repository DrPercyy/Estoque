# Imagem base

FROM python:3.12-slim


# Diretório de trabalho

WORKDIR /app


# Dependências do sistema

RUN apt-get update && apt-get install -y build-essential libpq-dev \

    && rm -rf /var/lib/apt/lists/*


# Copia requirements e instala pacotes Python

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt


# Copia todo o código

COPY . .


# Comando para iniciar o Django com Gunicorn

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "estoque.wsgi:application"]

