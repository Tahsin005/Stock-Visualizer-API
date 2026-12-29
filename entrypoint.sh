#!/bin/sh
set -e

python manage.py migrate --noinput

# Seed initial stock data once when the database is empty
python manage.py shell -c "
from stocks.models import Stock
if not Stock.objects.exists():
    from django.core.management import call_command
    call_command('load_json')
    print(f'Seeded {Stock.objects.count()} stock records.')
else:
    print(f'Database already has {Stock.objects.count()} stock records; skipping seed.')
"

exec python manage.py runserver 0.0.0.0:8000
