# Implement a method called insertAtBeginning(self, data)
# that inserts a new node at the beginning of the linked list.


from Linkedlist.Ex2 import LinkedList


class l1(LinkedList):

    def insertAtBeginning(self, data):

        tempnode = self.Node(data)

        temp = self.head
        self.head = tempnode
        self.head.next =temp

