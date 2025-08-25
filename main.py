student_list = []
score_list = []

count = int(input("Please enter count of students: "))

start_index = 1

while start_index <= count:
    print(f"======== Student {start_index}")

    student = {
        "firstname": input("Please enter first name: "),
        "lastname": input("Please enter last name: "),
        "score": float(input("Please enter score: "))
    }

    student_list.append(student)
    score_list.append(student["score"])

    start_index += 1

average = sum(score_list) / count

print(f"Average is {round(average, 2)}")

min_score = min(score_list)

print(f"======== Min Student (Min Score: {min_score})")

index = 0

while index < len(student_list):
    student = student_list[index]
    if student["score"] == min_score:
        print(student["firstname"], student["lastname"])

    index += 1


max_score = max(score_list)

print(f"======== Top Student (Max Score: {max_score})")

index = 0

while index < len(student_list):
    student = student_list[index]
    if student["score"] == max_score:
        print(student["firstname"], student["lastname"])

    index += 1
