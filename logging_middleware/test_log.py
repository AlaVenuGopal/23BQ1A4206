import requests

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJhbGF2ZW51Z29wYWwuYWlAZ21haWwuY29tIiwiZXhwIjoxNzgwNjM0NDYyLCJpYXQiOjE3ODA2MzM1NjIsImlzcyI6IkFmZm9yZCBNZWRpY2FsIFRlY2hub2xvZ2llcyBQcml2YXRlIExpbWl0ZWQiLCJqdGkiOiI5NDNhNGMyYi0xZGQ2LTQ5OWUtYjE4Mi01YzE1NjllNzQ2Y2MiLCJsb2NhbGUiOiJlbi1JTiIsIm5hbWUiOiJ2ZW51IGdvcGFsIGFsYSIsInN1YiI6IjczNTFmNjIwLTZhOTQtNDgwZC05MGM5LWJkZDA0NjM1NzZmNSJ9LCJlbWFpbCI6ImFsYXZlbnVnb3BhbC5haUBnbWFpbC5jb20iLCJuYW1lIjoidmVudSBnb3BhbCBhbGEiLCJyb2xsTm8iOiIyM2JxMWE0MjA2IiwiYWNjZXNzQ29kZSI6IlFRZEVZeSIsImNsaWVudElEIjoiNzM1MWY2MjAtNmE5NC00ODBkLTkwYzktYmRkMDQ2MzU3NmY1IiwiY2xpZW50U2VjcmV0IjoiYUdXalFLRHVjekpKTXVTTiJ9.mr9e53NtYrwFuOrwJjmNwIZLUZpiuEB_F2yGf8uV8Ec"

url = "http://4.224.186.213/evaluation-service/logs"

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

data = {
    "stack": "backend",
    "level": "info",
    "package": "handler",
    "message": "Testing logging API"
}

response = requests.post(
    url,
    json=data,
    headers=headers,
    timeout=20
)

print(response.status_code)
print(response.text)