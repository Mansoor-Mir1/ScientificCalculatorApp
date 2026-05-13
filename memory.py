class Memory:
    def __init__(self):
        self.__value = 0      # private

    def store(self, value):
        self.__value = value
        print(f"Stored {value} in memory.")

    def recall(self):
        print(f"Memory value: {self.__value}")
        return self.__value

    def clear(self):
        self.__value = 0
        print("Memory cleared.")