#####Assignment1#####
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

########Assignment 2############
import numpy as np

np.random.seed(42)

temperature=np.random.uniform(-10.0,40.0, (365,5))

print(f"shape: {temperature.shape}")
print(f"dimensions: {temperature.ndim}")
print(f"data type: {temperature.dtype}")
print(f"size:  {temperature.size}")

sales=np.random.randint(1000,5000,(12,4))

ide=np.identity(5)
arr=np.arange(0,100,2,int)

print("January data")
print(temperature[:30 , :])

print("Summer data")
print(temperature[151:242,:])

print("weekends")
print(temperature[5::7,:])

mask=temperature>31
print(temperature[mask])


for i in range(5):
    a=temperature[:,i]
    mask = a<0
    print(f"freezing days in city number {i+1} is: {len(a[mask])}")

comf=(temperature>=15) & (temperature<=25)

print(temperature[comf]) # comforting

mask=temperature<-5
print(np.where(mask,-5.0,temperature)) #Replace temperatures below -5°C with -5

print(temperature[[0,100,200,300,364],:]) # days 0,100,200,300,364 from each city

print("quearterly averages")
seasons=np.array_split(temperature, 4)
season_avg = np.array([q.mean(axis=0) for q in seasons])
print(season_avg)

print("descending sort by mean")
avgs=temperature.mean(axis=0)
idx=np.argsort(avgs)[::-1]
print(temperature[:,idx])

print("mean for each city")
print(temperature.mean(axis=0))

print("median for each city")
print(np.median(temperature,axis=0))

print("deviation for each city")
print(np.std(temperature,axis=0))

print("hottest for each city")
hot=np.argmax(temperature,axis=0)
print(temperature[[hot],[0,1,2,3,4]])

print("coldest for each city")
cold=np.argmin(temperature,axis=0)
print(temperature[[cold],[0,1,2,3,4]])


print("max-min for each city")
print(temperature.max(axis=0)-temperature.min(axis=0)) #subtraction of same-size arrays

print("correlation")
print(np.corrcoef(np.transpose(temperature)))

#2sales

print("total sales per category")
print(np.sum(sales,axis=0))


print("average sales per category")
print(np.average(sales,axis=0))

print("best month")
print(np.argmax(np.sum(sales,axis=1))+1)

print("best category")
print(np.argmax(np.sum(sales,axis=0))+1)

#3advanced
print("7days")
res=np.zeros((358,5))
for i in range(365-7) :
    res[i,:]=(np.average(temperature[i:i+6][:],axis=0))
print(res)

print("z-score")
mean=np.mean(temperature,axis=0)
deviation=np.std(temperature,axis=0)
print((temperature-mean)/deviation)

print("percentiles")
print(np.percentile(temperature,[25,50,75],axis=0))

########Assignment 3##########
from random import random

import numpy as np

np.random.seed(42)

###data generatin

## creating random data
data=np.zeros((100,90,4))

data[:,:,0]=np.random.randint(2000,15001,(100,90))
data[:,:,1]=np.random.uniform(1500,3501,(100,90))
data[:,:,2]=np.random.uniform(20,181,(100,90))
data[:,:,3]=np.random.randint(60,121,(100,90))


## 5% with nans
random_idx=np.random.choice(100*90*4+1,5*90*4,False)

flatt=data.flatten()
flatt[random_idx]=np.nan
data=flatt.reshape((100,90,4))

## 2% with unrealistic
random_idx=np.random.choice(100*90*4+1,2*90*4,False)

flatt=data.flatten()
flatt[random_idx]=-1
data=flatt.reshape((100,90,4))

##metdata id age gender
metdata=np.zeros((100,3))
metdata[:,0]=np.arange(1,101)
metdata[:,1]=np.random.randint(18,71,100)
metdata[:,2]=np.random.randint(0,2,100)

###cleaning validation

def handle_missing(data):
    for i in range(4):
        mean=np.mean(data[:,:,i])
        data[:,:,i]=np.nan_to_num(data[:,:,i],mean)
    return data

def remove_outliners(data,metric_index):
    cur=data[:,:,metric_index]
    Q1=np.percentile(cur,25)
    Q2=np.percentile(cur,75)
    IQR=Q2-Q1
    median=np.median(cur)
    mask = (cur<Q1-1.5*IQR) | (cur>Q2+1.5*IQR)
    cur[mask]=median
    data[:,:,metric_index]=cur
    return data

for i in range(4):
    data=remove_outliners(data,i)


data=handle_missing(data)
if np.sum(np.isnan(data))==0: print("correct")
else :print("incorrect")

###analysis

##behavior patterns
#average metric per user over days
avg_metric=np.mean(data,axis=1)
#top 10 active
metric_means=np.mean(avg_metric, axis=0)   # shape (4,)
metric_stds=np.std(avg_metric, axis=0)     # shape (4,)

metric_stds[metric_stds==0]=1.0

z_scores=(avg_metric-metric_means)/metric_stds  # shape (100, 4)

combined_z=np.sum(z_scores,axis=1)  # shape (100,)

top10_idx=np.argsort(combined_z)[::-1][:10]  # indices of top 10 users

top10_user_ids = metdata[top10_idx, 0].astype(int)
print(f"top 10 active ids {top10_user_ids}")

#most consistent
user_std=np.std(data,axis=1)
avg_std=np.mean(user_std,axis=1)
cons_idx = np.argsort(avg_std)[:5]
ids=metdata[cons_idx,0].astype(int)
print(f"top consistent 10 {ids}")
#classify
daily=np.mean(data,axis=0)
user_mean_steps = daily[:, 0]

q25, q75 = np.percentile(user_mean_steps, [25, 75])

activity_level = np.empty(user_mean_steps.shape, dtype='<U6')  # string array

activity_level[user_mean_steps < q25] = 'Low'
activity_level[(user_mean_steps >= q25) & (user_mean_steps <= q75)] = 'Medium'
activity_level[user_mean_steps > q75] = 'High'

unique, counts = np.unique(activity_level, return_counts=True)
print(f"activity level counts:  {dict(zip(unique, counts))}")

for i in range(10):
    print(f"User {i+1}: Avg steps = {user_mean_steps[i]:.1f}, Level = {activity_level[i]}")

##temporal trends
daily=np.mean(data,axis=0)
#7day
def rolling_average(arr, window=7):
    """Compute 1D rolling average with same length."""
    kernel = np.ones(window) / window
    return np.convolve(arr, kernel, mode='same')

rolling_7d = np.zeros_like(daily)
for i in range(4):
    rolling_7d[:, i] = rolling_average(daily[:, i], window=7)

#weekly patterns
for day in range(7):
    cur=daily[day::7,:]  ## cur will have only current weekdays
    print(f"day:{day} avg:{np.mean(cur,axis=0)}")
#trend?
x = np.arange(90)
X = np.vstack([x, np.ones_like(x)]).T  # design matrix
trend_slopes = np.zeros(4)
for i in range(4):
    y = daily[:, i]
    slope, _ = np.linalg.lstsq(X, y, rcond=None)[0]
    trend_slopes[i] = slope  # positive = increasing, negative = decreasing
#growth by month
m1=daily[0:30].mean(axis=0)
m2=daily[30:60].mean(axis=0)
m3=daily[60:90].mean(axis=0)
print(f"first grow: {m2/m1}, second grow {m3/m2}")

##goal achivement
#define goals
steps_goal=8000
calories_goal=2000
active_goal=60

#achievement rate
avg_metrics=np.mean(data,axis=1)
steps_achieved=data[:,:,0]>=8000
calories_achieved=data[:,:,1]>=2000
active_achieved=data[:,:,2]>=60

all_achieved=steps_achieved & calories_achieved & active_achieved
all_rate=( np.sum(all_achieved,axis=1)/90 )*100

#who did 80>
print(np.where(all_rate>80)[0])
