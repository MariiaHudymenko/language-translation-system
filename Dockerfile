FROM python:3.12

WORKDIR /Hudymenko

COPY . .

RUN pip install googletrans==3.1.0a0

CMD ["python", "gtrans3.py"]