class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += f"@{len(s)}@" + s 
        return encoded 

    def decode(self, s: str) -> List[str]:
        decoded = []
        counter = 0       
        while counter < len(s):
            str_start = s.find("@", counter+1) + 1
            str_end = str_start + int(s[counter+1:str_start-1])

            decoded.append(s[str_start:str_end])
            counter = str_end

        return decoded
