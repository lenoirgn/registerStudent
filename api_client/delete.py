import requests
id=int(input('entrez un id: '))
endpoint=f"http://127.0.0.1:8000/{id}/delete"
response=requests.delete(endpoint)
print(response.status_code)