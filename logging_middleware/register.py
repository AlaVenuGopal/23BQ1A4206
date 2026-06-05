import requests

url = "http://4.224.186.213/evaluation-service/register"

data = {
    "email": "alavenugopal.ai@gmail.com",
    "name": "Venu Gopal Ala",
    "mobileNo": "9949799104",
    "githubUsername": "AlaVenuGopal",
    "rollNo": "23BQ1A4206",
    "accessCode": "QQdEYy"
}

r = requests.post(url, json=data)

print(r.status_code)
print(r.text)