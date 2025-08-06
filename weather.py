import requests
import pprint

def Weather():

    api_address = 'http://api.openweathermap.org/data/2.5/weather?appid=fb31f2a63018e13514ed878f828c0191&q='
    
    city = input("Enter the city name: ")
    
    url = api_address + city

    json_data = requests.get(url).json()

    format_add = json_data['main']
    print("Weather is {0} Temperature is minimum {1} Celcius and maximum is {2} Celcius"
      .format(json_data['weather'][0]['main'],
              int(format_add['temp_min'] - 273),
              int(format_add['temp_max'] - 273)))
    # pprint.pprint(json_data)  

Weather()
