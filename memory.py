class Memory:
    def __init__(self):
        self.__value = 0
        self.__is_set = False        # tracks if user stored something

    def store(self, value):
        try:
            self.__value = float(value)
            self.__is_set = True
            print(f"  Stored {self.__value} in memory.")
        except ValueError:
            print("  Error: Only numbers can be stored in memory.")   # fix #13

    def recall(self):
        if not self.__is_set:
            print("  Memory is empty. Nothing stored yet.")           # fix #14
        else:
            print(f"  Memory value: {self.__value}")

    def recall_value(self):
        return self.__value

    def clear(self):
        self.__value = 0
        self.__is_set = False
        print("  Memory cleared.")