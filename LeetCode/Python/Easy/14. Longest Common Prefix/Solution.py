class Node:
    def __init__(self):
        self.c = [None]*26
        self.cnt = 0

class Solution:
    def insert(self,wrd):
        root = self.root
        for i in range(len(wrd)):
            idx = ord(wrd[i]) - ord('a')
            if root.c[idx] == None:
                root.c[idx] = Node()
            root = root.c[idx]
            root.cnt += 1
    
    def longestCommonPrefix(self, strs: list[str]) -> str:
        self.root = Node()
        for i in strs:
            self.insert(i)

        if not strs:
            return ""

        root = self.root
        ans = ""
        while True:
            found = False
            for i in range(26):
                child = root.c[i]
                if child is not None and child.cnt == len(strs):
                    ans += chr(i + ord('a'))
                    root = child
                    found = True
                    break
            if not found:
                break
        return ans
            
        