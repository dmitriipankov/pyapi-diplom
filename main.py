from cataas import Cataas
from YandexDisk import YD

import json
import uuid
import sys
import time


def save_file_metadata_to_local_json(data):
    """
    Функция записи данных о загруженном файле в json файл
    Если в данных есть имя, то передаем его в имя файла.
    Если нет, то добавляем уникальное имя uuid
    """
    if data['name']:
        file_name = data['name'].split('.')[0]
    else: file_name = f'data_{uuid.uuid4()}'

    with open(f'json/{file_name}.json', 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, ensure_ascii=False, indent=4)

    print(f'Сохранено: {file_name}.json')

def main():
    token = input('Введите токен Вашего ЯндексДиска: ')
    
    if not token:
        print('Токен не введён!')
        sys.exit(1)

    YD_client = YD(token)
    check_token = YD_client.check_token()

    if check_token != 200:
        print('Токен не прошел проверку!')
        sys.exit(1)
    
    text = input('Введите текст для картинки с котиком: ')

    if not text:
        print('Текст не введен!')
        sys.exit(1)

    cat = Cataas()
    
    cat.text = text

    image_url = cat.get_cat_says_text()['image_url']
    file_name = cat.get_cat_says_text()['file_name']

    if not image_url or not file_name:
        print('Озображение не получено')
        sys.exit(1)

    create_folder = YD_client.create_folder()
    if create_folder not in (200, 201, 409):
        print('Каталог не создан')
        sys.exit(1)

    upload = YD_client.upload_from_url(image_url,file_name)

    if upload >= 300:
        print('Файл не выгружен')
        sys.exit(1)

    # ждем пока выгрузиться файл и после запрашиваем данные по нему 
    time.sleep(1)
    data = YD_client.get_file_metadata(file_name)

    if data:
        save_file_metadata_to_local_json(data)
    else: print('Отсутствуют данные для сохранения в файл.')

if __name__ == '__main__':
    main()