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
