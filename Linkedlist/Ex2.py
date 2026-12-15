# counting the number of nodes present in the linked list

class LinkedList:
    def __init__(self):
        self.head = None


    class Node:
        def __init__(self,data):
            self.data =data
            self.next = None

    # =====================================
    # Count Number of nodes
    # =====================================
    def countNumberNodes(self):

        self.nc = 0

        temp = self.head

        while temp != None:
            self.nc += 1
            temp = temp.next

        return self.nc

    # =====================================
    # Display
    # =====================================
    def Display(self):

        temp = self.head

        while temp != None:
            print(temp.data, "--->", end="")
            temp = temp.next

        print(None)
    # =====================================
    # Searching
    # =====================================
    def search(self, data):
        temp = self.head
        idx = 0

        while temp != None:
            if temp.data == data:
                return idx
            idx += 1
            temp = temp.next
        else:
            return -1

    # =====================================
    # Insert at starting
    # =====================================
    def insertAtBeginning(self, data):

        tempnode = self.Node(data)

        temp = self.head
        self.head = tempnode
        self.head.next = temp

    # =====================================
    # Insert at End
    # =====================================

    def insertAtEnd(self, data):

        tempnode = self.Node(data)

        # If the linked list is empty
        if self.head is None:
            self.head = tempnode
            return

        temp = self.head

        while temp.next != None:
            temp = temp.next

        temp.next = tempnode


    # =====================================
    # Insert at Particular position
    # =====================================

    def insertAtPosition(self, data, idx):

        iidx = 0

        tempnode = self.Node(data)
        temp = self.head

        if idx == iidx:
            self.insertAtBeginning(data)
            return

        while temp != None:

            if iidx == idx-1:
                tempnode.next = temp.next
                temp.next =tempnode
                return

            iidx += 1
            temp = temp.next

        else:
            print("Invalid insertion ")

    # =====================================
    # Delete At starting
    # =====================================
    def deleteAtBeginning(self):
        if self.head != None:
            self.head = self.head.next
        else:
            print("Empty")


    # =====================================
    # Delete At End
    # =====================================
    def deleteAtEnd(self):

        # Write your code here
        if self.head == None:
            print("Empty")
            return

        if self.head.next  == None:
            self.head =None
            return

        temp = self.head

        while temp.next.next != None:

            temp = temp.next

        temp.next = None

    # =====================================
    # Delete At Specific index OR position
    # =====================================

    def deleteAtPosition(self, idx):

        iidx = 0
        if iidx == idx:
            if self.head != None:
                self.head = self.head.next
                return

        temp = self.head
        while temp != None:

            if iidx == idx-1:

                if temp.next == None:
                    print("Invalid index")
                    return

                t = temp.next
                temp.next =t.next
                return
            iidx +=1
            temp = temp.next
        print("Invalid index")

    # =====================================
    # reverse linked list
    # =====================================

    def reverse(self):

        prev = None
        temp = self.head

        while temp != None:

            nextnode = temp.next

            temp.next =prev

            prev = temp

            temp = nextnode

        self.head = prev












ll = LinkedList()
n1 = LinkedList.Node(10)
n2 = LinkedList.Node(20)
n3 = LinkedList.Node(30)
n4 = LinkedList.Node(40)

ll.head =n1

ll.head.next = n2
ll.head.next.next = n3
ll.head.next.next.next =n4
# ll.head.next.next.next.next=n4
# ll.head =n1
# n1.next = n2
# n2.next = n3
# n3.next = n4


ll.Display()
print(ll.countNumberNodes())

print(ll.search(20))

ll.insertAtBeginning(100)
ll.Display()

ll.insertAtBeginning(1)
ll.Display()

ll.insertAtEnd(22)
ll.Display()

ll.insertAtPosition(500,3)

ll.Display()

ll.insertAtPosition(520,3)

ll.Display()
ll.insertAtPosition(500,0)

ll.Display()

ll.deleteAtBeginning()
ll.Display()

ll.deleteAtBeginning()
ll.Display()

ll.deleteAtEnd()

ll.Display()


ll.Display()

ll.reverse()

ll.Display()