import requests 
import json
from pathlib import Path

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# api_key = 'b7dc5a4c5b04a8425aca2e29fbffb36d'

# url = f'https://api.openweathermap.org/data/2.5/weather?q=Salvador,BR&units=metric&appid={api_key}'

def extract_weather_data(url:str) -> list:
    try:
        response = requests.get(url)
    except Exception as e:
        logging.error(f"Erro de conexão: {e}")

    if response.status_code != 200:
        logging.error("Erro na requisição!")
        return []
    
    data = response.json()


    if not data:
        logging.warning("Nenhum dado retornado!")
        return []

    output_path = 'data/weather_data.json'
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w')as f:
        json.dump(data, f, indent=4)

    logging.info(f"Arquivo salvo em {output_path}")

    return data

if __name__ == '__main__':
    pass
    # extract_weather_data(url)