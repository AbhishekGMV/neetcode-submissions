class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isalnum(c):
            return ord('A') <= ord(c) <= ord('Z') or ord('a') <= ord(c) <= ord('z') or ord('0') <= ord(c) <= ord('9')

        j = len(s) - 1
        i = 0
        while i < j:
            
            while i < j and ((s[i] == " ") or (not isalnum(s[i]))):
                i += 1
            
            while i < j and ((s[j] == " ") or (not isalnum(s[j]))):
                j -= 1


            if s[i].lower() != s[j].lower():
                return False
            j -= 1
            i += 1
        return True