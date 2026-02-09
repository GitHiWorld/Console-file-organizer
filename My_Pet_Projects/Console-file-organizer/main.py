class App:
    def __init__(self):
        self.Organaizer = Organsizer()
        self.a = ">>>"

    def run(self):
        while True:
            user_input = input(self.a)


class Organsizer:
    def __init__(self, cmd):
        self.__command = cmd


a = App()
a.run()
