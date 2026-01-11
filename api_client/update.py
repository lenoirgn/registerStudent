import requests

endpoint="http://127.0.0.1:8000/etudiant/10/update"
response=requests.put(endpoint,json={"id":10,"nom":"Bah","prenom":"FantaUpdateWithMixin","INE":"INE010","mail":"fanta.bahUpdateWithMixin@mail.com","phone":"770000010","nationale":"Guinée-Bissau","date_de_naissance":"2002-09-14","date_debut":"2023-09-10","departement":"Biologie","moyenne":16.5})
print(response.json())
print(response.status_code)