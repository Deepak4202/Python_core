from Linkedlist.Ex2 import LinkedList


class l1(LinkedList):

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


ll = l1()

n1 = ll.Node(10)
n2 = ll.Node(20)
n3 = ll.Node(30)
n4 = ll.Node(40)

ll.head = n1

n1.next = n2
n2.next = n3
n3.next = n4

ll.Display()

print(ll.search(20))
print(ll.search(40))
print(ll.search(50))