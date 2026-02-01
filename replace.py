import pandas as pd


threats = pd.read_excel('rr1.xlsx')

def replace_description(row):
    threat_name = row['Наименование угрозы']
    description = row['Описание']
    if 'К этому семейству относятся' in description:
        description = description.replace('К этому семейству относятся', f'К семейству \"{threat_name}\" относятся')
    if 'Вредоносные программы этого семейства' in description:
        description = description.replace('Вредоносные программы этого семейства', f'Вредоносные программы семейства \"{threat_name}\"')
    if 'Приложения этого семейства' in description:
        description = description.replace('Приложения этого семейства', f'Объекты с сигнатурой \"{threat_name}\"')
    if 'К этому семейству' in description:
        description = description.replace('К этому семейству', f'К семейству \"{threat_name}\"')
    if 'В данное семейство' in description:
        description = description.replace('В данное семейство', f'В семейство \"{threat_name}\"')
    if 'Вредоносное ПО,' in description:
        description = description.replace('Вредоносное ПО,', f'Объекты с сигнатурой \"{threat_name}\" - вредоносное ПО,')
    if 'Троянская программа,' in description:
        description = description.replace('Троянская программа,', f'Объекты с сигнатурой \"{threat_name}\" - троянская программа,')
    if 'Относится к семейству' in description:
        description = description.replace('Относится к семейству', f'Объекты с сигнатурой \"{threat_name}\" относятся к семейству')
    if 'этого семейства' in description:
        description = description.replace('этого семейства', f'семейства \"{threat_name}\"')
    if 'Эта программа' in description:
        description = description.replace('Эта программа', f'Программа с сигнатурой \"{threat_name}\"')
    if 'данного семейства' in description:
        description = description.replace('данного семейства', f'семейства \"{threat_name}\"')
    if 'Программа,' in description:
        description = description.replace('Программа,', f'ПО с сигнатурой \"{threat_name}\" - программа,')
    if 'К данному семейству' in description:
        description = description.replace('К данному семейству', f'К семейству \"{threat_name}\"')
    if 'Троянец' in description:
        description = description.replace('Троянец', f'Объект с сигнатурой \"{threat_name}\"')
    if 'Троянский конь,' in description:
        description = description.replace('Троянский конь,', f'Объект с сигнатурой \"{threat_name}\" - троянский конь,')
    if 'Этот конструктор' in description:
        description = description.replace('Этот конструктор', f'Конструктор с сигнатурой \"{threat_name}\"')
    if 'Вредоносная программа, предназначенная' in description:
        description = description.replace('Вредоносная программа, предназначенная', f'Объект с сигнатурой \"{threat_name}\" - вредоносная программа, предназначенная')
    if 'Интернет-червь,' in description:
        description = description.replace('Интернет-червь,', f'Объект с сигнатурой \"{threat_name}\" - интернет-червь,')
    if 'Интернет-червь.' in description:
        description = description.replace('Интернет-червь.', f'Объект с сигнатурой \"{threat_name}\" - интернет-червь.')
    if 'Вирус-червь,' in description:
        description = description.replace('Вирус-червь,', f'Объект с сигнатурой \"{threat_name}\" - вирус-червь,')
    if 'Вирус-червь.' in description:
        description = description.replace('Вирус-червь.', f'Объект с сигнатурой \"{threat_name}\" - вирус-червь.')
    if 'Этот интернет-червь' in description:
        description = description.replace('Этот интернет-червь', f'Интернет-червь с сигнатурой \"{threat_name}\"')
    if 'Простой червь' in description:
        description = description.replace('Простой червь', f'Объект с сигнатурой \"{threat_name}\" - простой червь')
    if 'Этот эксплоит' in description:
        description = description.replace('Этот эксплоит', f'Эксплоит с сигнатурой \"{threat_name}\"')
    if 'Программное обеспечение, предназначенное' in description:
        description = description.replace('Программное обеспечение, предназначенное', f'Объект с сигнатурой \"{threat_name}\" - программное обеспечение, предназначенное')
    if 'Хакерская утилита.' in description:
        description = description.replace('Хакерская утилита.', f'Объект с сигнатурой \"{threat_name}\" - хакерская утилита.')
    if 'Данная программа' in description:
        description = description.replace('Данная программа', f'Программа с сигнатурой \"{threat_name}\"')
    if 'Программа-обман.' in description:
        description = description.replace('Программа-обман.', f'Объект с сигнатурой \"{threat_name}\" - программа-обман.')
    if 'Программа-обман.' in description:
        description = description.replace('Программа-обман.', f'Объект с сигнатурой \"{threat_name}\" - программа-обман.')
    if 'Программа — червь' in description:
        description = description.replace('Программа — червь', f'Объект с сигнатурой \"{threat_name}\" - червь')
    if 'Данная атака' in description:
        description = description.replace('Данная атака', f'Атака с сигнатурой \"{threat_name}\"')
    if 'JS-скрипт, который' in description:
        description = description.replace('JS-скрипт, который', f'Объект с сигнатурой \"{threat_name}\" - JS-скрипт, который')
    if '»' in description:
        description = description.replace('»', f'\"')
    if '«' in description:
        description = description.replace('«', f'\"')
    if 'Примитивный троянец.' in description:
        description = description.replace('Примитивный троянец.', f'Троянское ВПО с сигнатурой \"{threat_name}\"')
    if 'Примитивный "троянец".' in description:
        description = description.replace('Примитивный "троянец".', f'Троянское ВПО с сигнатурой \"{threat_name}\"')
    if 'Очень опасный резидентный вирус.' in description:
        description = description.replace('Очень опасный резидентный вирус.', f'Объект с сигнатурой \"{threat_name}\" - резидентный вирус.')
    if 'Опасный резидентный вирус.' in description:
        description = description.replace('Опасный резидентный вирус.', f'Объект с сигнатурой \"{threat_name}\" - резидентный вирус.')
    if 'Резидентный неопасный вирус.' in description:
        description = description.replace('Резидентный неопасный вирус.', f'Объект с сигнатурой \"{threat_name}\" - резидентный вирус.')
    if 'Неопасный резидентный вирус.' in description:
        description = description.replace('Неопасный резидентный вирус.', f'Объект с сигнатурой \"{threat_name}\" - резидентный вирус.')
    if 'Безобидный резидентный полиморфик-вирус.' in description:
        description = description.replace('Безобидный резидентный полиморфик-вирус.', f'Объект с сигнатурой \"{threat_name}\" - резидентный вирус.')
    if 'Очень опасные резидентные вирусы' in description:
        description = description.replace('Очень опасные резидентные вирусы', f'Объекты с сигнатурой \"{threat_name}\" - резидентные вирусы')
    if 'Опасные резидентные вирусы' in description:
        description = description.replace('Опасные резидентные вирусы', f'Объекты с сигнатурой \"{threat_name}\" - резидентные вирусы')
    if 'Резидентные неопасные вирусы' in description:
        description = description.replace('Резидентные неопасные вирусы', f'Объекты с сигнатурой \"{threat_name}\" - резидентные вирусы')
    if 'Неопасные резидентные вирусы' in description:
        description = description.replace('Неопасные резидентные вирусы', f'Объекты с сигнатурой \"{threat_name}\" - резидентные вирусы')
    if 'Безобидные резидентные полиморфик-вирусы' in description:
        description = description.replace('Безобидные резидентные полиморфик-вирусы', f'Объекты с сигнатурой \"{threat_name}\" - резидентные вируы')
    if 'Этот червь' in description:
        description = description.replace('Этот червь', f'Червь с сигнатурой \"{threat_name}\"')
    if 'Этот интернет червь' in description:
        description = description.replace('Этот интернет червь', f'Интернет-червь с сигнатурой \"{threat_name}\"')
    if 'Данный червь' in description:
        description = description.replace('Данный червь', f'Червь с сигнатурой \"{threat_name}\"')
    if 'Данный файл детектируется' in description:
        description = description.replace('Данный файл детектируется', f'Файл с сигнатурой \"{threat_name}\" детектируется')
    return description

threats['Описание'] = threats.apply(replace_description, axis=1)

threats.to_excel('rr2.xlsx', index=False)