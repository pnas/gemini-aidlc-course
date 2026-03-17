FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1
ENV PORT=8080

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/

# Create a non-root user and switch to it
RUN addgroup --system app && adduser --system --group app
RUN chown -R app:app /app
USER app

# Note: We skip collectstatic here for build speed in this example, 
# but in production it should be run either here or in CD pipeline.
# RUN python manage.py collectstatic --noinput

CMD exec gunicorn ideation_portal.wsgi:application --bind 0.0.0.0:$PORT --workers 2
