import time
import os
import sys
import psycopg2
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    """Await load DB"""
    
    def handle(self, *args, **options):
        db_params = {
            'host': os.environ.get('DB_HOST', 'db'),
            'port': os.environ.get('DB_PORT', '5432'),
            'database': os.environ.get('DB_NAME', 'postgres'),
            'user': os.environ.get('DB_USER', 'postgres'),
            'password': os.environ.get('DB_PASSWORD', ''),
        }
        
        max_retries = 30
        for _ in range(max_retries):
            try:
                conn = psycopg2.connect(**db_params)
                conn.close()
                self.stdout.write('DB is ready')
                return
            except psycopg2.OperationalError:
                time.sleep(2)
            except Exception as e:
                self.stdout.write(f"Unknown error: {e}")
        
        self.stdout.write('Failed connect to DB')
        self.stdout.write(f"Параметры подключения: {db_params}")
        sys.exit(1)