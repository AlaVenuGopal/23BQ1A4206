import requests

url = "http://4.224.186.213/evaluation-service/auth"

data = {
    "email": "alavenugopal.ai@gmail.com",
    "name": "venu gopal ala",
    "rollNo": "23bq1a4206",
    "accessCode": "QQdEYy",
    "clientID": "7351f620-6a94-480d-90c9-bdd0463576f5",
    "clientSecret": "aGWjQKDuczJJMuSN"
}

r = requests.post(url, json=data)

print(r.status_code)
print(r.text)