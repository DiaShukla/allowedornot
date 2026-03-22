# 1) Ask the student if they had a medical cause and store the answer in `medical_cause`.
#    (Also clean the input so it becomes either 'Y' or 'N'.)
medical_cause = input("Did you have a medical cause? Enter yes or no")
# 2) If `medical_cause` is 'Y':
#    - Print that the student is allowed to attend the exam.
if medical_cause == "yes":
    print("You are allowed to enter the exam")
else:
    atten = int(input("what is your attendance percentage?"))
    if atten >= 75:
        print("you are allowed to enter the exam")
    else:
        print("not allowed")

# 3) Otherwise (medical_cause is 'N'):
#    a) Ask for the student’s attendance percentage and store it in `atten`.
#    b) If `atten` is 75 or more:
#       - Print "Allowed"
#    c) Else:
#       - Print "Not allowed"