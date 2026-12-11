class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        i = int(area**0.5)
        while area%i !=0:
            i-=1
        return [area//i,i]
