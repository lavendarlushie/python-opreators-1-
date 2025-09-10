print("Enter the marks of 4 subjects :")
math=int(input("Enter the marks of Maths : "))
science=int(input("Enter the marks of Science : "))
english=int(input("Enter the marks of English : "))
hindi=int(input("Enter the marks of Hindi : "))

sum=math+science+english+hindi
percentage=(sum/400)*100

print("The total marks of All Subject is :",sum)
print("The percentage of All Subject is : ",percentage)