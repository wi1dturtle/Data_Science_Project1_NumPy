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

activity_level = np.empty(user_mean_steps.shape, dtype=str)  # string array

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






