# calculate_average(scores: list) -> float

def calculate_average(scores):
    sum=0
    for score in scores:
        sum+=score
    return round(sum/len(scores),2)

def assign_grade(score):
    if (89.50<=score<=100.00): return "A"
    if (79.50<=score<=89.40): return "B"
    if (69.50<=score<=79.40): return "C"
    if (59.50<=score<=69.40): return "D"
    if score<=59.4: return "F"

def check_eligibilty(student_dict, total_classes):
    scores=student_dict.get("scores")
    attendance=student_dict.get("attendance")
    if calculate_average(scores)<60 : return (0,"Low average")
    if ((attendance/total_classes)*100)<75 : return(0,"Insufficient attendance")
    return (1,"Well Done!")

def find_top_performers(students,n):
    lst=[]
    top=[]
    for key in students :
        tup=(calculate_average(students.get(key).get("scores")),key)
        lst.append(tup)
    lst.sort()
    for i in range(n):
        top.append( ( lst[len(lst)-i-1][1] , lst[len(lst)-i-1][0] ) )
    return top

def generate_report(students):
    total=len(students)
    att=0
    succ=0
    high=0
    low=100
    sum=0
    for key in students :
        att+=students.get(key).get("attendance")/30  # suppose that total classes were 30
        if check_eligibilty(students.get(key),30) : succ+=1
        avg=calculate_average( students.get(key).get("scores") )
        sum+=avg
        if high<avg : high=avg
        if low>avg : low=avg

    return {"total_students": total,"passed_count": succ, "failed_count": total-succ,
    "class_average": round(sum/total,2), "highest_score": high, "lowest_score": low,
    "average_attendance_rate": round(att/total,2) }

students = {
    "S001": {"name": "Alice Johnson",   "scores": [88, 92, 79, 85], "attendance": 28},
    "S002": {"name": "Brian Smith",     "scores": [76, 81, 74, 69], "attendance": 26},
    "S003": {"name": "Catherine Lee",   "scores": [95, 89, 91, 94], "attendance": 30},
    "S004": {"name": "Daniel Brown",    "scores": [67, 72, 70, 65], "attendance": 22},
    "S005": {"name": "Emily Davis",     "scores": [82, 85, 80, 88], "attendance": 27},
    "S006": {"name": "Frank Wilson",    "scores": [90, 93, 97, 92], "attendance": 29},
    "S007": {"name": "Grace Miller",    "scores": [55, 60, 58, 62], "attendance": 20},
    "S008": {"name": "Henry Thompson",  "scores": [78, 74, 82, 79], "attendance": 25},
    "S009": {"name": "Irene Anderson",  "scores": [84, 90, 87, 89], "attendance": 28},
    "S010": {"name": "Jack Martinez",   "scores": [69, 73, 70, 75], "attendance": 24}
}

print("=== COURSE STATISTICS ===")
rep=generate_report(students)
print(f"Total Students: {rep.get("total_students")}")

perc=( rep.get("passed_count")/rep.get("total_students") )*100
print(f"Passed: {rep.get("passed_count")} ({perc}%)")

perc=( rep.get("failed_count")/rep.get("total_students") )*100
print(f"Failed: {rep.get("failed_count")} ({perc}%)")

print(f"Class Average: {rep.get("class_average")}")

print(f"Average Attendance Rate: {rep.get("average_attendance_rate")*100}%")


print("=== TOP 5 PERFORMERS ===")
top=find_top_performers(students,5)
for i in range(5):
    name=students.get(top[i][0]).get("name")
    print(f"{i+1}. {top[i][0]} - {name}: {top[i][1]} ({assign_grade(top[i][1])})")

print("=== STUDENTS WHO FAILED ===")
for key in students:
    check=check_eligibilty(students.get(key),30)
    if check[0] == False :
        if check[1] == "Low average" :
            print(f"{key} - {check[1]} ({calculate_average(students.get(key).get("scores"))})")
        else :
            print(f"{key} - {check[1]} ({students.get(key).get("attendance")}/30)")


print("=== GRADE DISTRIBUTION ===")
grades = { "A" : 0, "B": 0, "C": 0, "D": 0, "E": 0, "F": 0}
a=0; b=0; c=0; d=0; e=0; f=0;
for key in students:
    grade=assign_grade( calculate_average(students.get(key).get("scores")) )
    if grade=="A" : a+=1
    if grade=="B" : b+=1
    if grade=="C" : c+=1
    if grade=="D" : d+=1
    if grade=="E" : e+=1
    if grade=="F" : f+=1

print(f"A: {a} students")
print(f"B: {b} students")
print(f"C: {c} students")
print(f"D: {d} students")
print(f"E: {e} students")
print(f"F: {f} students")

