import requests

endpoint="http://127.0.0.1:8000/create/"
response=requests.post(endpoint,json={"nom":"Bah","prenom":"Aminata","INE":"987654321","mail":"aminata.bah@example.com","phone":"770112233","nationale":"Canada","date_de_naissance":"1999-05-14","date_debut":"2026-02-10","departement":"Mathématiques","moyenne":14.2})
print(response.json())
print(response.status_code)