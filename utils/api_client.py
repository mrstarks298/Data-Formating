# utils/api_client.py
import requests
import json
import time


def fetch_question_from_api(question_id):
    """Fetch question details from Acadza API"""
    url = "https://api.acadza.in/question/details"
    
    headers = {
        'Accept': 'application/json',
        'Accept-Language': 'en-GB,en-US;q=0.9,en;q=0.8,hi;q=0.7',
        'Authorization': '',
        'Connection': 'keep-alive',
        'Content-Type': 'application/json',
        'Origin': 'https://www.acadza.com',
        'Referer': 'https://www.acadza.com/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'cross-site',
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
        'course': 'undefined',
        'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'questionId': question_id
    }
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            print(f"Fetching question {question_id}, attempt {attempt + 1}")
            response = requests.post(url, headers=headers, data='', timeout=30)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"HTTP {response.status_code} for question {question_id}")
                
        except requests.exceptions.RequestException as e:
            print(f"Request exception: {e}")
            
        if attempt < max_retries - 1:
            time.sleep(2 ** attempt)  # Exponential backoff
    
    return None


def update_question_in_api(question_id, processed_data):
    """Update question in Acadza API"""
    url = "https://api.acadza.in/question/update/field"
    
    headers = {
        'Content-Type': 'application/json',
        'questionId': question_id
    }
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            print(f"Updating question {question_id}, attempt {attempt + 1}")
            response = requests.put(url, headers=headers, data=json.dumps(processed_data), timeout=30)
            
            if response.status_code == 200:
                return True
            else:
                print(f"Update failed: HTTP {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"Update exception: {e}")
            
        if attempt < max_retries - 1:
            time.sleep(2 ** attempt)
    
    return False