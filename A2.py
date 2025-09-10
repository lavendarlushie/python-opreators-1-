amount=int(input("Enter the amount : "))

note_1=(amount//100)
note_2=(amount%100)//50
note_3=(((amount%100)%50)//10)

print("The count of 100 rupee note : ",note_1)
print("\n The count of 50 rupee note : ",note_2)
print("\n The count of 10 rupee note : ",note_3)
