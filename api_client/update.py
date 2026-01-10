import requests

endpoint="http://127.0.0.1:8000/etudiant/11/update"
response=requests.put(endpoint,json={"nom": "Sow", "prenom": "Mamadou", "INE": "123456789", "mail": "mamadouUpdate@mail.com", "phone": "777888999", "nationale": "Mali", "date_de_naissance": "2000-01-01", "date_debut": "2026-01-09", "departement": "Informatique", "moyenne": 15.5})
print(response.json())
print(response.status_code)