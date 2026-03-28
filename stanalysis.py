students=int(input("number of students"))
mark=[]
for i in range(students):
    marks=int(input("student marks"))
    mark.append(marks)
for j in mark:
    print(j)
    j=j+1
heighestmarks=max(mark)
lowestmarks=min(mark)
totalmarks=sum(mark)
average=totalmarks/students
print(heighestmarks)
print(lowestmarks)
print(totalmarks)
print(average)
    
