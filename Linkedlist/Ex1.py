class ll:

    def __init__(self):
        self.head = None

    class node:

        def __init__(self,data):
            self.data = data
            self.next = None


    def dispaly(self):

        temp = self.head

        while temp != None:
            print(temp.data, "----->" , end="")
            temp = temp.next

        print(None)

a1 = ll.node(10)
a2 = ll.node(20)
a3 = ll.node(30)
a1.next = a2
a2.next = a3

linkedlist = ll()
linkedlist.head = a1
linkedlist.dispaly()


