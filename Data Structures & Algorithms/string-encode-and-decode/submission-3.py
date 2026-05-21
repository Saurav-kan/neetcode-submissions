from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for element in strs:
            encoded.append(str(len(element)))
            encoded.append("`")
            encoded.append(element)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:

        res = []
        i = 0
        n = len(s)

        while i < n:
            length_digits = []
            while i < n and s[i] != "`":
                length_digits.append(s[i])
                i += 1

            length = int("".join(length_digits))
            i += 1  # skip over the backtick

            part = s[i : i + length]
            res.append(part)

            i += length

        return res
