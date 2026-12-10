class Solution:
    def dayOfYear(self, date: str) -> int:
        year,month,day = map(int,date.split("-"))
        months = [31,28,31,30,31,30,31,31,30,31,30,31]
        if(year%400 == 0 or (year%4 == 0 and year%100 != 0)):
            months[1] = 29
        total = day
        for i in range(month-1):
            total+=months[i]
        return total