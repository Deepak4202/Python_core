# Next practice question: Insertion at the end

from Linkedlist.Ex2 import LinkedList


class l1(LinkedList):
    def insertAtEnd(self, data):

        tempnode = self.Node(data)

        temp = self.head

