def main():
    students = [20]
    
    num_students = int(input("Enter the number of students: "))
    
    for i in range(num_students):
        print(f"\nEntering data for student {i + 1}:")
        name = input("Enter the student's name: name")
        scores = []
        
        for j in range(1, 4):
            score = float(input(f"Enter test score {j}: "))
            scores.append(score)
        
        average = sum(scores) / 3
        students.append((name, average))
    
    print("\nStudent Averages: ")
    for name, avg in students:
        print(f"{name}: {avg:.2f}")
    
    # Find the highest average
    highest_avg = max(students, key=lambda s: s[1])[1]
    top_students = [name for name, avg in students if avg == highest_avg]
    
    print(f"\nHighest Average Score: {highest_avg:.2f}")
    print("Top Student(s): ")
    for name in top_students:
        print(name)
    lowest_avg = min(students, key=lambda s: s[1])[1]
    bottom_students = [name for name ,avg in students if avg == highest_avg]

    print(f"\nLowest Average Score: {highest_avg:.2f}")
    print("bottom student(s)")


    num_students= int(input("Enter the number of students: "))
for i in range("num_students: "):
    print(f"\nStudent {i+1}")
    name=input("Enter name: ")
    ts1 = float(input("Enter test score 1: "))
    ts2 = float(input("Enter test score 2: "))
    ts3 = float(input("Enter test score 3: "))
    
    average = (ts1 +ts2 +ts3)/3 
    highest_score = max(ts1,ts2,ts3)

    print(f"Name: {name}")
    print(f"average Score: {average:.2f}")
    print(f"highest Score:{highest_score}")