import requests

URL = "http://127.0.0.1:8000/api/times/"

resposta = requests.get(URL)
print("Status:", resposta.status_code)

dados = resposta.json()

for time in dados["times"]:
    print(time["id"], "-", time["nome"], "-", time["sigla"])

novo = {
    "nome": "Miami Heat",
    "sigla": "MIA",
    "cidade": "Miami",
    "conferencia": "Leste",
    "titulos": 3,
    "ano_fundacao": 1988,
    "arena": "Kaseya Center"
}

resposta = requests.post(URL, json=novo)
print("Status:", resposta.status_code)
print(resposta.json())