# BUILT-IN SORT SORTED
# SORTS JUMBLED NUMBERS IN ORDER
'''arr = list(map(int,input("Enter Elements:").split()))
result=sorted(arr)
print(result)'''

# BUILT-IN SORT()
'''words=input("Enter Words:").split()
words.sort(reverse=True) #prints in reverse order
words.sort()
print(words)'''

# SORT CHARACTERS IN A STRING
'''s=input("Enter a String:")
sorted_char=sorted(s)
print(sorted_char) # prints every element seperately in list
print("".join(sorted_char)) # no-action'''

# write a code to sort a string manually, without any sort/sorted inbuilt functions
'''s=input("Enter a String:")
arr=list(s)
n=len(arr)
for i in range(n):
    for j in range(0,n-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print(arr) #prints words seperately
print("".join(arr))'''

# SORT WITH LENGTH
'''words=input("Enter Languages:").split()
words.sort(key=len) # with one attribute, counts as no.of words and prints in ascending order
print(words)''' 

'''words=input("Enter Languages:").split()
words.sort(key=len,reverse=True) # we can take two or three attributes, counts as no.of words and prints in descending order
print(words)'''

# write a code to perfoem "PANCAKE SORT"

'''def flip(arr,k):
    start=0
    while start<k:
        arr[start],arr[k]=arr[k],arr[start]
        start+=1
        k-=1
def pc_sort(arr):
    n=len(arr)
    for curr_size in range(n,1,-1):
        max_index=arr.index(max(arr[:curr_size]))
        if max_index!=curr_size-1:
            flip(arr,max_index)
            flip(arr,curr_size-1)

arr=list(map(int,input("Enter Elements:").split()))
# pancake = pc, k=small element
pc_sort(arr)
print(arr)'''