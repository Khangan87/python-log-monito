import requests

# The following URL is a placeholder and will always fail; used intentionally to test error handling.
url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)
    print("status code:", response.status_code)
    response.raise_for_status()
    data = response.json()
    print("Post id:", data.get("id", "N/A"))
    print("Post title:", data.get("title", "N/A"))
    print("user id:", data.get("userId", "N/A"))
except requests.exceptions.HTTPError as error:
    print("HTTP Error :", error)
except requests.exceptions.Timeout as error:
    print("API request timed out:", error)
except requests.exceptions.ConnectionError as error:
    print("Connection Error:", error)
except requests.exceptions.RequestException as error:
    print("Request Failed:", error)