import time
import matplotlib.pyplot as plt

def linear_search(arr, target):
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

def measure_time(f, arr, target):
    start = time.time()
    f(arr, target)
    end = time.time()
    return end - start

xpoints = [10, 100, 1_000, 10_000, 100_000, 1_000_000]

linear_avg = []
binary_avg = []

for n in xpoints:
    linear_times = []
    binary_times = []
    target = n
    arr = list(range(1, n + 1))
    for i in range(10):
        linear_times.append(measure_time(linear_search, arr, target))
        binary_times.append(measure_time(binary_search, arr, target))
    
    linear_avg.append(sum(linear_times) / 10)
    binary_avg.append(sum(binary_times) / 10)

# print(linear_avg)
# print(binary_avg)

linear_avg = [data * 1000 for data in linear_avg]
binary_avg = [data * 1000 for data in binary_avg]

plt.title("Binary Search Performance")
plt.xlabel("Array Size")
plt.ylabel("Execution Time (mili seconds)")
plt.plot(xpoints, binary_avg, color =  "blue", label="Binary Search")
plt.savefig("Binary.PNG")
plt.show()

plt.title("Linear Search Performance")
plt.xlabel("Array Size")
plt.ylabel("Execution Time (mili seconds)")
plt.plot(xpoints, linear_avg, color = "red", label="Linear Search")
plt.savefig("Linear.PNG")
plt.show()

plt.title("Linear vs Binary search Performance")
plt.xlabel("Array size")
plt.ylabel("Execution Time (mili seconds)")
plt.plot(xpoints, linear_avg, color = "red", label="Linear Search")
plt.plot(xpoints, binary_avg, color =  "blue", label="Binary Search")
plt.legend()
plt.savefig("Linear_Binary.PNG")
plt.show()