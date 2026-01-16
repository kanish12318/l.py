def binary_search(arr, target):
    left=0
    right=len(arr)-1
    steps=0
    while left<=right:
      steps+=1


      mid=(left+right)//2
      print(f"step {steps}: left={left}, right={right}, mid=({mid} value={arr[mid]})")
      if arr[mid]==target:
            return mid, steps
      elif arr[mid]<target:
            left=mid+1
      else:
            right=mid-1
    print("number not found")
    return -1
number=[1,2,3,4,5,6,18,78,88,99]
binary_search(number, 18)