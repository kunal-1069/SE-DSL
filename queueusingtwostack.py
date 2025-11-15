class QueueUsingStacks:
    def __init__(self):
        self.stack1 = []  # For enqueue operations
        self.stack2 = []  # For dequeue operations
    
    def enqueue(self, item):
        self.stack1.append(item)
        print(f"Enqueued: {item}")
    
    def dequeue(self):
        if not self.stack1 and not self.stack2:
            print("Queue is empty! Cannot dequeue.")
            return None
        
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        
        item = self.stack2.pop()
        print(f"Dequeued: {item}")
        return item
    
    def peek(self):
        if not self.stack1 and not self.stack2:
            print("Queue is empty!")
            return None
        
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        
        print(f"Front element: {self.stack2[-1]}")
        return self.stack2[-1]
    
    def is_empty(self):
        empty = len(self.stack1) == 0 and len(self.stack2) == 0
        print("Queue is empty!" if empty else "Queue is not empty.")
        return empty
    
    def size(self):
        size = len(self.stack1) + len(self.stack2)
        print(f"Queue size: {size}")
        return size
    
    def display(self):
        queue_elements = list(reversed(self.stack2)) + self.stack1
        print(f"Queue (front to rear): {queue_elements}")
        print(f"Stack1 (enqueue): {self.stack1}")
        print(f"Stack2 (dequeue): {self.stack2}")
        print(f"Size: {self.size()}\n")


def main():
    q = QueueUsingStacks()
    
    while True:
        print("\n----Queue using Two Stacks---")
        print("1 - Enqueue")
        print("2 - Dequeue")
        print("3 - Peek")
        print("4 - Is Empty?")
        print("5 - Size")
        print("6 - Display")
        print("7 - Exit")

        
        choice = int(input("Enter your choice (1–7): "))
        

        if choice == 1:
            item = input("Enter item to enqueue: ")
            q.enqueue(item)
        elif choice == 2:
            q.dequeue()
        elif choice == 3:
            q.peek()
        elif choice == 4:
            q.is_empty()
        elif choice == 5:
            q.size()
        elif choice == 6:
            q.display()
        elif choice == 7:
            print("Thank You!")
            break
        else:
            print("Invalid choice! Please select a valid option.")



if __name__ == "__main__":
    main()
