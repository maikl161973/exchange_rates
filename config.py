
CryptoCurrencyParams = {
    'host': 'https://min-api.cryptocompare.com',
    'api_url': '/data/price',
    'fsim_param': 'fsym',
    'tsim_param': 'tsyms',
    'timeout': 300
}

TOKEN = 'TELEGRAM_BOT_TOKEN'

# Получаем данные только по реально нужным нам валютам
BotParams = {
    'currency': {
        'евро': 'EUR',
        'доллар': 'USD',
        'юань': 'CNY',
        'иена': 'JPY'
    }
}
