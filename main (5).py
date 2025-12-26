
def secondlargest(arr):
    maxim=arr[0]
    secmax=-1
    if len(arr)<=1:
        return-1
    for i in range(len(arr)):
        if arr[i]>maxim:
            secmax=maxim
            maxim=arr[i]
        elif arr[i]<maxim and arr[i]>secmax:
            secmax=arr[i]
    return secmax

arr=list(map(int,input().split()))
print(secondlargest(arr))

def find_unique(arr):
    d={}
    for i in range(len(arr)):
        if arr[i] in d:
            d[arr[i]]+=-1
        else:
            d[arr[i]]=-1
    for key,value in d.items():
        if value==-1:
            return key
            
arr=list(map(int,input().split()))
print(find_unique(arr))
