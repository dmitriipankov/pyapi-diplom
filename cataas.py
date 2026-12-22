import requests
import re
import sys

class Cataas:
    """Класс для работы с API cataas.com"""
    base_url = 'https://cataas.com/cat/'
     
    def __init__(self,text = ''):
        self._text = text

    @property
    def text(self):
        return self._text

    @text.setter
    def text(self, new_text):
        formatted_text = re.sub(r'[\\/:*?"<>|]', '_', new_text.strip())
        self._text = formatted_text   

    def get_cat_says_text(self):
        """ Получение изображения с текстом """
        
        image_url = f'{self.base_url}says/{self._text}'

        image = requests.get(image_url, stream=True, timeout=30)

        image.raise_for_status()

        file_type = image.headers.get('Content-Type').split('/')[-1]
        file_name = f'{self.text}.{file_type}' 

        return {
            'image_url': image_url,
            'file_name': file_name
        }
    