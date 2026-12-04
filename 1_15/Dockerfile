FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN python -m pip install -r requirements.txt
RUN mkdir /data
ENV MESSAGE="Hello"
EXPOSE 5000
ENTRYPOINT ["python","app.py"]