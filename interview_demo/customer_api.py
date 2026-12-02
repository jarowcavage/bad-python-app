import requests

def get_customer(url):
    return requests.get(url, verify=False, timeout=10)
