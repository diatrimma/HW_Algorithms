class ListByNasta:
    def __init__(self, data=None):
        self.head = None
        self.tail = None
        self.data = input()

    def length(self):
        node_count = 0
        current_node = self.head
        while current_node:
            node_count += 1
            current_node = current_node.next
        return node_count

    def insert(self, position = 0):
        new_node = self.data
        list_length = len(str(new_node))

        if position < 0 or position > list_length:
            raise IndexError("Position out of range")

        if list_length % 2 == 0:
            current_from_head = self.head
            current_from_tail = self.tail
            prev_from_head = None
            prev_from_tail = None
            head_pos = 0
            tail_pos = list_length - 1

            while head_pos < position and tail_pos > position:
                prev_from_head = current_from_head
                current_from_head = current_from_head.next
                head_pos += 1

                prev_from_tail = current_from_tail
                current_from_tail = current_from_tail.next
                tail_pos -= 1

            if prev_from_head:
                prev_from_head.next = new_node
                new_node.next = current_from_head
            else:
                self.head = new_node
                new_node.next = current_from_head
        else:
            current_from_head = self.head
            current_from_tail = self.tail
            prev_from_head = None
            prev_from_tail = None
            head_pos = 0
            tail_pos = list_length - 1

            while head_pos < position and tail_pos > position:
                prev_from_head = current_from_head
                current_from_head = current_from_head.next
                head_pos += 1

                prev_from_tail = current_from_tail
                current_from_tail = current_from_tail.next
                tail_pos -= 1

            if prev_from_head:
                prev_from_head.next = new_node
                new_node.next = current_from_head
            else:
                self.head = new_node
                new_node.next = current_from_head

    def print_list(self, new_node):
        new_node = self.head
        if not new_node:
            print("List is empty")
            return
        while new_node:
            print(new_node.data)
            new_node = new_node.next
        print("None")

