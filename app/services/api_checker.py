import requests
import time

def check_api_health(url: str):
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5)
        end_time = time.time()

        response_time = int((end_time - start_time) * 1000)

        return {
            "status": response.status_code,
            "response_time": response_time,
            "healthy": response.status_code == 200
        }

    except requests.exceptions.RequestException:
        return {
            "status": None,
            "response_time": None,
            "healthy": False
        }