from django.core.management.base import BaseCommand
from stocks.models import Stock
import json

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        with open('stocks/data.json', 'r') as f:
            data = json.load(f)
            stocks = [
                Stock(
                    date=entry["date"],
                    trade_code=entry["trade_code"],
                    high=str(entry["high"]).replace(",", ""),
                    low=str(entry["low"]).replace(",", ""),
                    open=str(entry["open"]).replace(",", ""),
                    close=str(entry["close"]).replace(",", ""),
                    volume=int(str(entry["volume"]).replace(",", ""))
                )
                for entry in data
            ]
            Stock.objects.bulk_create(stocks, batch_size=1000)
