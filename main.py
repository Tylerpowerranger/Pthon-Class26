#Using class & objects
class op_prime():
    def __init__(self):
        self.bee=""
    def get_word(self):
        self.bee=input("Enter the word:")
    def print_word(self):
        print("The result is:",self.bee.upper())
matrix=op_prime()
matrix.get_word()
matrix.print_word()