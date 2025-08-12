from datetime import datetime , timedelta
import aiohttp
import asyncio
import sys
import json
class PrivatBankAPI:
    async def get_exchange_rates(self , date:str)->dict:
        async with aiohttp.ClientSession() as session:
            async with session.get(f'https://api.privatbank.ua/p24api/exchange_rates?json&date={date}') as response:
                if response.status != 200:
                    raise Exception(f"Error fetching data: status {response.status}")
                data = await response.json()
                for rate in data.get('exchangeRate', []):
                    if rate.get('currency') == 'USD':
                        usd = {
                            'sale': rate.get('saleRate'),
                            'purchase': rate.get('purchaseRate')
                        }
                    elif rate.get('currency') == 'EUR':
                        eur = {
                            'sale': rate.get('saleRate'),
                            'purchase': rate.get('purchaseRate')
                        }
                return {'USD': usd, 'EUR': eur}
        

class ConsoleApp:
    def __init__(self,days):
        self.days = days
        self.api = PrivatBankAPI()

    async def run(self):
        result = []
        today = datetime.today()
        for i in range(self.days):
            date_str = (today - timedelta(days=i)).strftime("%d.%m.%Y")
            rates = await self.api.get_exchange_rates(date_str)
            result.append({date_str:rates})
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        days = int(sys.argv[1])
        if days < 1 or days > 10:
            raise ValueError()
    except ValueError:
        print("від 1 до 10")
        sys.exit(1)

    app = ConsoleApp(days)
    asyncio.run(app.run())
