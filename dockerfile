FROM python:3.11-slim
RUN mkdir /NazarenkoEO
WORKDIR /NazarenkoEO
COPY . .
RUN pip install googletrans==3.1.0a0
CMD ["python", "gtrans3.py"] 