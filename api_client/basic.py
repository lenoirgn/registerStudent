import requests

endpoint="http://127.0.0.1:8000/create/"
response=requests.post(endpoint,{"nom": "Diallo", "prenom": "Moussa", "INE": "123456789", "mail": "moussa@mail.com", "phone": "777888999", "nationale": "USA", "date_de_naissance": "2000-01-01", "date_debut": "2026-01-09", "departement": "Informatique", "moyenne": 15.5})
print(response.json())
print(response.status_code)