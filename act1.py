def aMean(arr,s):
    sum = 0
    for i in range(0,s):
      sum += arr[i]
    return float(sum/s)
def aMed (arr,s):
    sorted(arr)
    if s % 2 != 0:
        return float(arr[int(s/2)])
    return float((arr[int((s-1)/2)] +arr[int(s/2)])/2.0)
arr = [1,2,3,4,5,6,7,8]
s = len(arr)
print("mean = ",aMean(arr,s))
print("median = ",aMed(arr,s))