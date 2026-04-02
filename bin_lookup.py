import requests
import concurrent.futures
from config import API_ENDPOINTS

def fetch_bin_info(card_number):
    def request_api(api_base_url):
        try:
            bin_to_check = card_number.replace(' ', '')[:6]
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
            }
            response = requests.get(f"{api_base_url}/{bin_to_check}", headers=headers, timeout=5)
            
            if response.status_code == 429:
                print(f"⏳ Límite alcanzado (429) en: {api_base_url}")
                return None
                
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            # VOLVEMOS A ACTIVAR EL PRINT DE ERROR
            print(f"⚠️ Error en {api_base_url}: {str(e)[:50]}")
            return None

    with concurrent.futures.ThreadPoolExecutor() as executor:
        results = list(executor.map(request_api, API_ENDPOINTS))
    
    for api_data in results:
        if api_data and isinstance(api_data, dict):
            # Lógica de extracción de datos...
            country = api_data.get('country', {})
            bank = api_data.get('bank', {})
            scheme = api_data.get('scheme', '')
            
            if not scheme: continue

            return {
                'scheme': scheme,
                'bank': bank.get('name', 'Unknown') if isinstance(bank, dict) else "Unknown",
                'country': country.get('name', 'N/A') if isinstance(country, dict) else "N/A",
                'three_d_secure': api_data.get('threeDSecureSupport', False)
            }
    return None
