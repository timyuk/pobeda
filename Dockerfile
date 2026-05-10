FROM python:3.13-slim

WORKDIR /project

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000


CMD ["python", "-m", "app.run"]