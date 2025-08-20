from django.shortcuts import render
from django.db import connection

# Create your views here.

def create_database():
    with connection.cursor() as cursor:
        cursor.execute("CREATE DATABASE complaint_feedback_db;")
        cursor.execute("CREATE USER postgres WITH PASSWORD 'root';")
        cursor.execute("ALTER ROLE postgres SET client_encoding TO 'utf8';")
        cursor.execute("ALTER ROLE postgres SET default_transaction_isolation TO 'read committed';")
        cursor.execute("ALTER ROLE postgres SET timezone TO 'UTC';")
        cursor.execute("GRANT ALL PRIVILEGES ON DATABASE complaint_feedback_db TO postgres;")
