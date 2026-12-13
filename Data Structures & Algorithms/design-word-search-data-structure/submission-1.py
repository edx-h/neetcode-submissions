class WordDictionary:

    def __init__(self):
        # build a Trie by using 
        self.endExist = set()
        self.trie = [[None for _ in range(26)] for _ in range(10000)]
        # root is always id = 0
        self.idx = 1

    def addWord(self, word: str) -> None:
        cursor = 0
        
        for c in word:
            offset = ord(c) - ord("a")
            # judge whether next letter already exists or not
            if not self.trie[cursor][offset]: # not exist yet
                self.trie[cursor][offset] = self.idx
                self.idx += 1
            
            cursor = self.trie[cursor][offset]

        # the last letter
        self.endExist.add(cursor)
        return

    def search(self, word: str) -> bool:
        cursor = 0
        idx = 0
        return self.dfs(cursor, idx, word)

    def dfs(self, cursor, idx, word):
        if idx == len(word):
            if cursor in self.endExist:
                return True
            else:
                return False

        c = word[idx]
        wildcard = False

        if c != ".":
            offsets = [ord(c) - ord("a")]
        else:
            wildcard = True
            offsets = [i for i in range(26)]

        validOffsets = []
        for offset in offsets:
            if not self.trie[cursor][offset]:
                if wildcard is False:
                    return False
            else:
                validOffsets.append(offset)
        
        idx += 1
        for validOffset in validOffsets:
            nextCursor = self.trie[cursor][validOffset]
            exists = self.dfs(nextCursor, idx, word)
            if exists:
                return True
            
        return False