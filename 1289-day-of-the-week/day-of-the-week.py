class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        months = [31,28,31,30,31,30,31,31,30,31,30,31]
        total = day-1
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            months[1] = 29
        for i in range(month-1):
            total+=months[i]
        for i in range(1971,year):
            if((i%400 == 0)or(i%4 == 0 and i%100 != 0)):
                total+=366
            else:
                total+=365
        days = ["Friday","Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday"]
        rem = total%7
        return days[rem]
        