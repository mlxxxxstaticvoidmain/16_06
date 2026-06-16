import requests

API_KEY = "42ad60c7edfe3775f6e6c5a32c01a5aa"  

def get_weather(city):      
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {              
        "q": city,          
        "appid": API_KEY,   
        "units": "metric",  
        "lang": "ru"        
    }                            
    try:                    
        response = requests.get(url, params=params, timeout=5)
                               
        response.raise_for_status()

        data = response.json()
        return {            
            "город": data["name"],
            "температура": data["main"]["temp"],
            "описание": data["weather"][0]["description"],
            "влажность": data["main"]["humidity"],
            "ветер": data["wind"]["speed"]
        }
        
    except requests.exceptions.Timeout:
        print(f"Ошибка: Таймаут запроса (превышены 5 секунд).")
        
    except requests.exceptions.HTTPError as e:
        if response.status_code == 401:
            print("Ошибка 401: Неверный API-ключ. Проверьте его на сайте OpenWeatherMap.")
        elif response.status_code == 404:
            print(f"Ошибка 404: Город '{city}' не найден. Проверьте название.")
        else:
            print(f"HTTP ошибка: {e}")

def main():
    city = input("Введите название города: ").strip()
    if not city:
        city = "Moscow"
        print(f"Используем город по умолчанию: {city}")
    
    weather_data = get_weather(city)
    
    if weather_data:
        print(f"\nПогода в городе {weather_data['город']}:")
        print(f"Температура: {weather_data['температура']} градусов")
        print(f"Описание: {weather_data['описание']}")
        print(f"Влажность: {weather_data['влажность']}%")
        print(f"Ветер: {weather_data['ветер']} м/с")
    else:
        print("Не удалось получить данные о погоде.")

if __name__ == "__main__":
    main()

    