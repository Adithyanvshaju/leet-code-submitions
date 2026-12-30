class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f ={}

        for i in arr:
            if i in f:
                f[i] +=1
            else :
                f[i] =1

        distinct = []
        for key,value in f.items():
            if value == 1:
                distinct.append(key)
        return distinct[k-1] if k-1 < len(distinct) else ""        