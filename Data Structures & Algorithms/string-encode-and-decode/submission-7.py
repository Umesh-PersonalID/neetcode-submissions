class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for i in strs:
            ans += str(len(i)) + "#" + i
        return ans
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while j < len(s) and s[j] != "#":
                j+=1
            num = int(s[i:j])
            res.append(s[j+1:num+j+1])
            i = num + j + 1
        return res


