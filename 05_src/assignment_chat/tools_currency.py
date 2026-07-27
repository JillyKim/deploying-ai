from langchain.tools import tool
import requests
import json


@tool
def get_exchange_rate(symbols: str) -> str:
    """
    An API call to an exchange rate is made.
    The API call is to https://data.fixer.io/api/latest?access_key=1ac466beb702739d88d8c44b4bad739c
    and takes a parameter currency. The base currency for exchange rate is Euro.
    """

    response = get_exchange_rate_from_service(symbols)
    exchange_rate = get_exchange_rate_from_response(symbols, response)
    return exchange_rate

def get_exchange_rate_from_service(symbols: str):
    url = "https://data.fixer.io/api/latest?access_key=1ac466beb702739d88d8c44b4bad739c"
    params = {
        "symbols": symbols.upper()
    }

    response = requests.get(url, params=params)
    return response


def get_exchange_rate_from_response(symbols: str, response: requests.Response) -> str:
    resp_dict = json.loads(response.text)
    rates = resp_dict.get("rates", "No rates found.")
    base = resp_dict.get("base", "Unknown base currency")
    date = resp_dict.get("date", "Unknown date")
    exchange_rate = f"As of {date}, based on {base}: {rates}"
    return exchange_rate

from assignment_chat.tools_currency import get_exchange_rate
print(get_exchange_rate.name)          # should print: get_exchange_rate
print(get_exchange_rate.description)   # should print your docstring





