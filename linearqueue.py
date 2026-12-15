class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
        
class LQueue:
    def __init__(self):
        self.front = self.rear = None

    # Enqueue an element into the queue
    def enqueue(self, new_node):
        if self.rear:
            self.rear.next = new_node
            self.rear = new_node
        else:
            self.front = self.rear = new_node

    # Dequeue an element from the queue
    def dequeue(self):
        temp = self.front
        print("deleted node:" ,temp.data)
        self.front = self.front.next
        temp = None
        if self.front == None:# if there is 
            print("Queue is empty now")
            self.rear = None
        temp = None

   # Display 
    def print(self):
        temp = self.front
        while temp:
            print(temp.data, end= "->")
            temp = temp.next
        print() 

     #  Reverse Queue using Stack
    def reverse(self):
        stack = []

        temp = self.front

        while temp:
            stack.append(temp.data)
            temp = temp.next

        self.front = self.rear = None

        while stack:
            self.enqueue(Node(stack.pop()))

    #  Merge two queues
    def merge(self, q2):
        if q2.front is None:
            return

        if self.front is None:
            self.front = q2.front
            self.rear = q2.rear
        else:
            self.rear.next = q2.front
            self.rear = q2.rear

        q2.front = q2.rear = None

    # Check whether two queues are identical
    def identical(self, q2):
        temp1 = self.front
        temp2 = q2.front

        while temp1 and temp2:
            if temp1.data != temp2.data:
                print("Queues are not identical")
                return

            temp1 = temp1.next
            temp2 = temp2.next

        if temp1 is None and temp2 is None:
            print("Queues are identical")
        else:
            print("Queues are not identical")
               
q1 = LQueue()
q2 = LQueue()

# Enqueue elements into first queue
q1.enqueue(Node(23))
q1.enqueue(Node(63))
q1.enqueue(Node(78))
q1.enqueue(Node(20))

print("First Queue:")
q1.print()

# Enqueue elements into second queue
q2.enqueue(Node(10))
q2.enqueue(Node(20))
q2.enqueue(Node(30))

print("\nSecond Queue:")
q2.print()

# Dequeue
q1.dequeue()
print("After Dequeue:")
q1.print()

# Reverse Queue
q1.reverse()
print("After Reversing Queue:")
q1.print()

# Merge two queues
q1.merge(q2)
print("After Merging Queues:")
q1.print()

# Check identical queues
q3 = LQueue()
q3.enqueue(Node(63))
q3.enqueue(Node(78))
q3.enqueue(Node(20))
q3.enqueue(Node(10))
q3.enqueue(Node(20))
q3.enqueue(Node(30))

print("\nChecking Identical Queues:")
q1.identical(q3)
