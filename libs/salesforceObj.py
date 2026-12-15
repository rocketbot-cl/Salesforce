import requests
import json



DEFAULT_CONNECT_TIMEOUT = 30  # segundos para establecer la conexión
DEFAULT_READ_TIMEOUT = 60     # segundos para esperar la respuesta


def to_seconds(value, default):
    try:
        value = float(value)
        return value if value > 0 else default
    except (TypeError, ValueError):
        return default


def request(method, url, timeout, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to Salesforce within {timeout[0]} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"Salesforce did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with Salesforce: {e}")


class SalesforceObj:

    def __init__(self, username, password, client_id, client_secret, token, domain, timeout=None):

            self.username = username
            self.password = password
            self.client_id = client_id
            self.client_secret = client_secret
            self.token = token
            self.domain = domain
            self.accessToken = ""
            self.timeout = (DEFAULT_CONNECT_TIMEOUT, to_seconds(timeout, DEFAULT_READ_TIMEOUT))

            data = {"grant_type":"password",
                    "client_id":f"{client_id}",
                    "client_secret":f"{client_secret}",
                    "username":f"{username}",
                    "password":f"{password}{token}"}
            
            r = request("post", f"https://{domain}.salesforce.com/services/oauth2/token", data=data, timeout=self.timeout)
            a = r.json()
            self.accessToken = a["access_token"]
            

    def getListResources(self):
        headers = {
            "Authorization" : f"Bearer {self.accessToken}",
            "X-PrettyPrint" : "1"
        }

        r = request("get", f"https://{self.domain}.salesforce.com/services/data/v52.0/", headers=headers, timeout=self.timeout)
        
        
        if (r.status_code == 200):
            return r.json()
        else:
            raise Exception(r.json()[0].get('message'))

    def getListObjects(self, resource):
        headers = {
            "Authorization" : f"Bearer {self.accessToken}",
            "X-PrettyPrint" : "1"
        }

        r = request("get", f"https://{self.domain}.salesforce.com/services/data/v52.0/{resource}/", headers=headers,timeout=self.timeout)

        if (r.status_code == 200):
            return r.json()
        else:
            raise Exception(r.json()[0].get('message'))

    def getMetadata(self, resource, theObject):
        headers = {
            "Authorization" : f"Bearer {self.accessToken}",
            "X-PrettyPrint" : "1"
        }

        r = request("get", f"https://{self.domain}.salesforce.com/services/data/v52.0/{resource}/{theObject}/", headers=headers,timeout=self.timeout)

        if (r.status_code == 200):
            return r.json()
        else:
            raise Exception(r.json()[0].get('message'))

    def createRecord(self, resource, theObject, data):
        headers = {
            "Authorization" : f"Bearer {self.accessToken}",
            "Content-Type" : "application/json",
            "X-PrettyPrint" : "1"
        }

        r = request("post", f"https://{self.domain}.salesforce.com/services/data/v52.0/{resource}/{theObject}/", headers=headers, data=data, timeout=self.timeout)

        if (r.status_code == 201):
            return r.json()
        else:
            raise Exception(r.json()[0].get('message'))

    def updateRecord(self, resource, theObject, record, data):
        headers = {
            "Authorization" : f"Bearer {self.accessToken}",
            "Content-Type" : "application/json",
            "X-PrettyPrint" : "1"
        }

        r = request("patch", f"https://{self.domain}.salesforce.com/services/data/v52.0/{resource}/{theObject}/{record}", headers=headers, data=data, timeout=self.timeout)

        if (r.status_code == 204 or r.status_code == 201):
            return True
        
        raise Exception(r.json()[0].get('message'))

    def deleteRecord(self, resource, theObject, record):
        headers = {
            "Authorization" : f"Bearer {self.accessToken}",
            "X-PrettyPrint" : "1"
        }

        r = request("delete", f"https://{self.domain}.salesforce.com/services/data/v52.0/{resource}/{theObject}/{record}", headers=headers, timeout=self.timeout)

        if (r.status_code == 204):
            return True
        
        raise Exception(r.json()[0].get('message'))

    def queryOnRecord(self, resource, theObject, record, query):

        headers = {
            "Authorization" : f"Bearer {self.accessToken}",
            "X-PrettyPrint" : "1"
        }
        if query != "":
            r = request("get", f"https://{self.domain}.salesforce.com/services/data/v52.0/{resource}/{theObject}/{record}?fields={query}", headers=headers, timeout=self.timeout)
        else:
            r = request("get", f"https://{self.domain}.salesforce.com/services/data/v52.0/{resource}/{theObject}/{record}", headers=headers, timeout=self.timeout)

        if (r.status_code == 200):
            return r.json()
        
        raise Exception(r.json()[0].get('message'))

