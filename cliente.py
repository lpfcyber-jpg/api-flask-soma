import requests

url = "http://127.0.0.1:5000/api/soma"

parametros = {
    "a": 10,
    "b": 15
}

resposta = requests.get(url, params=parametros)

print(resposta.json())