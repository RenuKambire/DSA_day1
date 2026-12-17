#write a program to add a node in the linked list
# add a node different positions
# how to display
# how to insert
# how to append
# how to delete the node from the linklist
class Node:
    def _init_(self,val):
        self.data =val
        self.next =None

class linkedList:
    def _init_(self):
        self.head =None
    def append(self, new_node):
        if(self.head==None):
            self.head=new_node
        else :
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=new_node #appending new node
    def print(self):
        count =0
        temp=self.head
        while temp:
            count+=1
            print(temp.data)
            temp=temp.nextd
        print(count)
list=linkedList()
n1 =Node(10)
n2= Node(20)
n3= Node(30)

list.append(n1)
list.append(n2)
list.append(n3)
list.append(Node(40))
list.print()