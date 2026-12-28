from collections import deque

queue = deque()

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        value = input("Enter value: ")
        queue.append(value)

    elif choice == "2":
        if queue:
            print("Removed:", queue.popleft())
        else:
            print("Queue is empty")

    elif choice == "3":
        print("Queue:", list(queue))

    elif choice == "4":
        break