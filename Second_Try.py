import requests

url = "https://api.platerecognizer.com/v1/plate-reader/"
headers = {
    "Authorization": "Token e75c7189f822c4789862045a823fc6e3390d08f6"
}

with open("images/R.jpg", "rb") as f:
    response = requests.post(url, files={"upload": f}, headers=headers)

print(response.json())