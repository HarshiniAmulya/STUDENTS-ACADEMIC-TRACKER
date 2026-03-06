import requests
import re

s = requests.Session()
login_url = 'http://127.0.0.1:8000/login/'
resp = s.get(login_url)
print('login page status', resp.status_code)

m = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', resp.text)
csrf = m.group(1) if m else None
print('csrf', csrf)

data = {'username':'test@student.com','password':'testpass123','csrfmiddlewaretoken':csrf}
resp2 = s.post(login_url, data=data, headers={'Referer': login_url})
print('post login', resp2.status_code)

resp3 = s.get('http://127.0.0.1:8000/dashboard/')
print('dashboard status', resp3.status_code)
print(resp3.text[:2000])
