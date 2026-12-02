import requests

def get_customer(url):
    return requests.get(url, verify=True, timeout=10)
