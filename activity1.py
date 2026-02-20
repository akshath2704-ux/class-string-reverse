class Reverse:
    def __init__(self, s=""):
        self.s = s

    def reverse_string(self):
        self.s = input("Enter a word: ")
        return self.s[::-1]
rev = Reverse()
print(rev.reverse_string())