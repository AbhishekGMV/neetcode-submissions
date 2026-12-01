class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sf = {}
        tf = {}

        if len(s) != len(t):
            return False

        for sc, tc in zip(s, t):
            sf[sc] = sf.get(sc, 0) + 1
            tf[tc] = tf.get(tc, 0) + 1 
        
        for k, v in sf.items():
            if k not in tf or tf[k] != sf[k]:
                return False
        return True