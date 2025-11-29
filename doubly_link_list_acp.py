class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
    def delete_from_begining(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
        else:
            self.head = self.head.next
            self.head.prev = None

    def delete_from_end(self):
        if self.head is None:
            print("List is empty")
            return 

        temp = self.head
        if temp.next is None:
            self.head = None
            return 
        
        while temp.next:
            temp = temp.next

        temp.prev.next = None

    def display_forward(self):
        temp = self.head
        print(f"Forward: ", end=" ")
        while temp:
            print(temp.data, end="<=>")
            temp = temp.next

    def display_backward(self):
        temp = self.head
        if temp is None:
            print("Backward: None")
            return
    
        while temp.next:
            temp = temp.next

        print("Backward: ", end=" ")
        while temp:
            print(temp.data, end=" <=> ")
            temp = temp.prev
        print("None")