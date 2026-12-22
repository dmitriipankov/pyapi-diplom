import requests

class YD:
    base_url = 'https://cloud-api.yandex.net/v1/disk'
    group_name = 'PYAPI-164'

    def __init__(self, token):
        self._headers = {'Authorization': f'OAuth {token}'}

    def check_token(self):
        response = requests.get(
                    url = self.base_url,
                    headers = self._headers
                    )
        
        return response.status_code       

    def create_folder(self, folder_name = group_name):
        url = f'{self.base_url}/resources'
        params = {'path': folder_name}

        response = requests.put(
            url = url,
            headers = self._headers,
            params = params
            )
 
        return response.status_code 
              
    def upload_from_url(self, file_url, file_name, folder_name = group_name):
        url = f'{self.base_url}/resources/upload'
        full_path = f'{folder_name}/{file_name}'
        params = {
            'url': file_url, 
            'path': full_path,
            'overwrite': 'true'
            }

        response = requests.post(url, headers=self._headers, params=params)

        return response.status_code
    
    def get_file_metadata(self, file_name, folder_name = group_name, fields = 'name,size'):
        url = f'{self.base_url}/resources/'
        full_path = f'{folder_name}/{file_name}'
        params = {
            'path': full_path,
            'fields': fields
        }

        response = requests.get(url, headers=self._headers, params=params)

        if response.status_code == 200:
            return response.json()
        