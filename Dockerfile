FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV DJANGO_SECRET_KEY=build-time-placeholder
ENV DJANGO_DEBUG=true
RUN python manage.py collectstatic --noinput

CMD sh -c "python manage.py migrate --noinput && gunicorn drop_web.wsgi:application --bind 0.0.0.0:${PORT:-8000}"
