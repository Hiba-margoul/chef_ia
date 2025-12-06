FROM python:3.9

WORKDIR /code

# Copier les requirements et installer
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copier le code
COPY . .

# Démarrer l'API sur le port 7860 (Obligatoire pour Hugging Face)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]