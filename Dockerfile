FROM /app.py
WORKDIR ~/healthtrack/flask-api
COPY 
RUN docker run -d -p '5000:5000' --name patient-api patient-api:v1
COPY ..
EXPOSE 5000
CMD ["python","app.py"]
