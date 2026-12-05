class TrieNode:

    def __init__(self):
        self.children = {}
        self.is_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if not c in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_word = True

    def search(self, word: str) -> bool:
        
        def recSearch(curr, word):
            for i in range(len(word)):
                if word[i] == '.':
                    for child in curr.children.values():
                        if recSearch(child, word[i+1:]):
                            return True
                    return False
                elif not word[i] in curr.children:
                    return False
                curr = curr.children[word[i]]

            return curr.is_word

        
        return recSearch(self.root, word)
