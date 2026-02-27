class Reverse:
    def __init__(self, s=""):
       
        self.s = input("Enter a word or sentence: ") if s == "" else s

    def reverse_string(self):
        
        words = self.s.split()  
        reversed_words = words[::-1]  
        reversed_sentence = " ".join(reversed_words)  
        return reversed_sentence
if __name__ == "__main__":
    obj = Reverse()
    print("Reversed string:", obj.reverse_string())