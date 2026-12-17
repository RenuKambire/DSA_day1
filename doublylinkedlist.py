class node:
    def __init__(self, value):
      self.prev = value
      self.data = value
      self.next = None
class Linkedlist:
    def __init__(self):
      self.head = None
    def append(self, new_node):
        temp = self.head
        if temp:
            while temp.next:
              temp.next = new_node
            temp.next=new_node  
            new_node.prev = temp
        else:
          self.head = new_node
    def insert(self, new_node,pos):
        temp = self.head
        if pos == 1:
          new_node.next = self.head
          self.head.prev= new_node
          self.head=new_node
          return
        else:
            p=1
            while(p!=pos-1 and temp.next):
                temp= temp.next
                p+=1
            new_node.next=temp.next
            if temp.next:
               temp.next.prev=new_node
               return   
    def print(self):
        temp = self.head
        print("list elements:", end=" ")
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        while(temp): # for reverse order
           print(temp.data, end=" ")
           temp = temp.prev    

list1 = Linkedlist()
list1.append(node(12))
list1.append(node(52)) 
list1.append(node(107))
list1.append(node(90))
list1.append(node(70))
list1.print()
list1.insert(node(5)6)
list1.print()

# write a function to print node values in rverse order in DLL
       

            