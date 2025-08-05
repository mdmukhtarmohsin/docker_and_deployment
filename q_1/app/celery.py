import os
from celery import Celery
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Celery application
def make_celery(app):
    celery = Celery(app.import_name, broker=os.getenv('CELERY_BROKER_URL'))
    celery.conf.update(app.config)
    return celery

# Create a Celery instance
celery_app = make_celery(app)

# Example task
@celery_app.task
def add(x, y):
    return x + y

# Example task with retry
@celery_app.task(bind=True, max_retries=3)
def fetch_data(self, url):
    try:
        # Simulate data fetching
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as exc:
        raise self.retry(exc=exc, countdown=60)

# Health check task
@celery_app.task
def health_check():
    return "Celery is running!"