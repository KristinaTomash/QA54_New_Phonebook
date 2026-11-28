# import logging
# from typing import TextIO
#
#
# #DEBUG -> INFO -> WARNING -> ERROR -> CRITICAL
#
# def configure_logger():
#     logging.basicConfig(
#         level=logging.INFO,
#         format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
#         # filename="test.log",
#         # filemode="w"
#     )


import logging


# DEBUG -> INFO -> WARNING -> ERROR -> CRITICAL

def configure_logger():
    logger = logging.getLogger()  # Получаем корневой логгер
    logger.setLevel(logging.DEBUG)

    # Создаём формат логирования
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # ДОБАВЛЕНО: обработчик для вывода логов в консоль
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
