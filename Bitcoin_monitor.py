import time
import requests
from plyer import notification


# For BTC 
api_link = 'https://economia.awesomeapi.com.br/last/BTC-BRL' #Url for API


# Building the search engine
def price_search():
    try:
        response = requests.get(api_link)
        data = response.json()
        price = float(data['BTCBRL']['bid']) # Extracts the current purchase price
        return price

    except Exception as error:
        print(f'Error connecting to the API: {error}')
        return None
    

# Building the notification message
def notification_message(price_in_time):
    notification.notify(
        title = "BTC price alert!",
        message = f"The current bitcoin value is: R$ {price_in_time:.2f}",
        app_name = 'CryptoTracker',
        timeout = 10  #Time the notification stays on the screen in seconds
    )

if __name__ == '__main__':
        print('Monitor started! searching current price...')

        last_price = 0  # Start price


        # Loop to run continuously, check every 30 seconds
        while True:
            current_price = price_search()

            if current_price and current_price != last_price:
                print(f'New price detected! R$ {current_price:.2f}')
                notification_message(current_price)
                last_price = current_price


            time.sleep(15)

