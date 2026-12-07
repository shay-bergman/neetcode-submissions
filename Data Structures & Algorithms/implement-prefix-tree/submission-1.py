class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if not c in curr.letters:
                curr.letters[c] = Node()
            curr = curr.letters[c]
        curr.end = True

    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if not c in curr.letters:
                return False
            curr = curr.letters[c]
        return curr.end
        
    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if not c in curr.letters:
                return False
            curr = curr.letters[c]
        return True
        

class Node:
    def __init__(self):
        self.letters = {}
        self.end = False