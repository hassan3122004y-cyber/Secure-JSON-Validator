import requests
import json

def check_api_security(url):
    print(f"--- Starting Security Audit: {url} ---")
    try:
        # إرسال طلب للموقع
        response = requests.get(url, timeout=10)
        
        # 1. فحص منطق الـ JSON
        try:
            response.json()
            print("[✓] JSON Logic: Valid and Parseable.")
        except json.JSONDecodeError:
            print("[X] JSON Logic Error: The server returned an invalid JSON format.")
            
        # 2. فحص رؤوس الحماية (Security Headers)
        headers_to_check = ['Content-Security-Policy', 'X-Content-Type-Options', 'X-Frame-Options']
        for header in headers_to_check:
            if header in response.headers:
                print(f"[✓] {header}: Found.")
            else:
                print(f"[!] Warning: {header} is missing. Potential security risk.")
                
    except Exception as e:
        print(f"Error connecting to the API: {e}")

if __name__ == "__main__":
    target_api = input("Enter the API URL to audit: ")
    check_api_security(target_api)
