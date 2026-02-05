print("Exam Eligibility Checker \n")

inp = int(input("Enter the fees for your upcoming exam(dollars): "))
print("\n")

inp_2 = int(input("Enter the attendance of your class(percentage): "))
print("\n")

inp_3 = int(input("Enter the marks of of your previous terminal exam: "))
print("\n")

if inp >= 100:
    if inp_2 >= 50:
        if inp_3 >= 40:
            print(f"Fees paid: {inp}\n Class Attendance: {inp_2}\n Marks of previous terminal exam: {inp_3}\n")
            print("Exam Eligibility: 70%")

elif inp >= 150:
    if inp_2 >=70:
        if inp_3 >= 70:
            print(f"Fees paid: {inp}\n Class Attendance: {inp_2}\n Marks of previous terminal exam: {inp_3}\n")
            print("Exam Eligibility: 80%")

elif inp >= 200:
    if inp_2 >= 80:
        if inp_3 >= 80:
            print(f"Fees paid: {inp}\n Class Attendance: {inp_2}\n Marks of previous terminal exam: {inp_3}\n")
            print("Exam Eligibility: 100%")

elif inp <= 50:
    if inp_2 <= 40:
        if inp_3 <= 30:
            print(f"Fees paid: {inp}\n Class Attendance: {inp_2}\n Marks of previous terminal exam: {inp_3}\n")
            print("Exam Eligibility: 0%")

else:
    print("Invalid output!")