import requests

def test_requests():
    try:
        r = requests.get("https://example.com", timeout=10)
        if r.status_code == 200:
            print("✅ requests работает! Получен ответ от example.com")
        else:
            print(f"⚠️ Статус: {r.status_code}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == '__main__':
    test_requests()