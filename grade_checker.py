print("grade Checker")



total_marks_of_english=float(input("Enter the  total makrs of english >> "))
obtained_marks_of_english=float(input("Enter the  total obtained makrs of english >> "))

total_marks_of_urdu=float(input("Enter the  total makrs of Urdu >> "))
obtained_marks_of_urdu=float(input("Enter the  total obtained makrs of Urdu >> "))

total_marks_of_math=float(input("Enter the  total makrs of Math >> "))
obtained_marks_of_math=float(input("Enter the  total obtained makrs of Math >> "))


total_marks=total_marks_of_urdu+total_marks_of_math+total_marks_of_english

total_obtained_marks=obtained_marks_of_english+obtained_marks_of_math+obtained_marks_of_urdu




percentage=(total_obtained_marks/total_marks) * 100


if percentage >= 90:
    print("Grade A")

elif percentage >= 80:
    print("Grade A")

elif percentage >= 70:
    print("Grade B")

elif percentage >= 60:
    print("Grade c")
else:
    print("fail")


print(f"your percentage is{percentage:.2f}")