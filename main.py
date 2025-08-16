from maxheap import MaxHeap

if __name__ == "__main__":
    nums = [15, 3, 17, 10, 84, 19, 6, 22, 9]
    heap = MaxHeap()

    print("Inserting values:")
    for num in nums:
        print(f"Insert {num}")
        heap.insert(num)

    print("\nPopping values in descending order:")
    result = []
    while len(heap) > 0:
        result.append(heap.pop())
    print(result)
