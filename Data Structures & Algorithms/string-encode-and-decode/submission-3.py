class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            encoded_string += "".join(f"{len(word)}@{word}")
        return encoded_string


    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i,j = 0,0
        while j < len(s):
            while s[j] != '@':
                j += 1
            k = int(s[i:j])
            decoded_strs.append(s[j + 1: j + k +1])
            j = j + k + 1
            i = j
        return decoded_strs
