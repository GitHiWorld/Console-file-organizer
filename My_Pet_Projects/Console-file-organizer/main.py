# Консольный файловый менеджер для Windows

import time
import os


class Organaizer:
    def __init__(self, a, b):
        self.__dect = a
        self.__action = b
        self.func(self.__action, self.__dect)

    def func(self, args, dicts):
        try:
            arg = int(args)
        except:
            raise TypeError("Указывать можно только число от 0 до 4 в ответе.")

        if arg < 0 or arg > 4:
            raise TypeError("Указывать можно только число от 0 до 4 в ответе.")
        elif arg == 0:
            return self.delit_funk(dicts)
        elif arg == 1:
            return self.create_funk(dicts)
        elif arg == 2:
            return self.remove_funk(dicts)
        elif arg == 3:
            return self.open_funk(dicts)
        elif arg == 4:
            return self.create_zip_funk(dicts)

    def delit_funk(self, arg):
        a = input("Введите имя файла. = ")
        del_name = arg + "\\" + a
        os.remove(del_name)

    def create_funk(self, arg):
        a = input("Введите имя файла. = ")
        open_name = arg + "\\" + a

    def remove_funk(self, arg):
        print("remove")

    def open_funk(self, arg):
        print("open")

    def create_zip_funk(self, arg):
        print("create_zip")

    def scan_aud(self, arg):
        all_tems = os.listdir(arg)
        return all_tems


def cmd():
    action = input(f"{dect} >>> ")
    return action


dect = input("Укажите деектиорию:= ")

while True:
    action = cmd()

    if action == "help":
        print(
            "Укажите действие: "
            "\n | Удалить файл. | [0] |"
            "\n | Создать файл | [1] |"
            "\n | Переместить файл в иную деекторию | [2] |"
            "\n | Открыть файл | [3] |"
            "\n | Создать Zip архив из файлов | [4] |"
            "\n _ Выберете подходящее действие: *[ activate n ] "
        )
    if action[0:8] == "activate":
        exempl = Organaizer(dect, action[9])

    if action == "stop":
        break
