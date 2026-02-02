class Node:
    def __init__(self, data = None, next = None):
        self.data = data
        self.next = next
        
class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_beginning(self, data):
        node = Node (data, self.head)
        self.head = node
        
    def print(self):
        if self.head is None:
            print("Linked List is empty.")
            return
        
        itr = self.head
        llstr =''
        while itr:
            llstr += str(itr.data) + " -> "
            itr = itr.next
        print(llstr)
    
    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(data, None)
            return 
        itr = self.head
        while itr.next:
            itr  = itr.next
            
        itr.next = Node(data, None)
    
    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)
    
    def calc_length(self):      
        itr = self.head 
        count = 0
        while itr:
            count +=1
            itr = itr.next
        return count
    
    def remove_at_index(self, key : int):
        if key<0 or key>self.calc_length():
            raise Exception("Not a valid Index")
        
        if key == 0:
            self.head = self.head.next
            print(f"Successfully removed the Element at {key} index")
            return 
        
        if self.head is None:
            print("Linked List is Empty. ")
            return
        itr = self.head
        for i in range(key-1):
            itr = itr.next
        itr.next = itr.next.next
        print(f"Successfully removed the Element at {key} index")
    
    def insert_at_index(self, data, index):
        if self.head is None:
            self.head = Node(data, None)
            return
        if index == 0:
            self.insert_at_beginning(data)
            return 
        itr = self.head
        for i in range(index-1):
            itr = itr.next
        node = Node(data, itr.next)
        itr.next = node
        
    def insert_after_value(self, data_after, data_to_insert):
        if self.head is None:
            print("Linked List is Empty")
            return
        if self.head.data==data_after:
            self.head.next = Node(data_to_insert,self.head.next)
            return       
        
        itr = self.head
        while itr:
            if itr.data == data_after:
                itr.next = Node(data_to_insert,itr.next)
                break
            itr = itr.next
            
    def remove_by_value(self, data):
        if self.head is None:
            print("Linked List is Empty. ")
            return
        
        if data == self.head.data:
            self.head = self.head.next
            return 
            
        itr = self.head 
        
        while itr.next:
            if itr.next.data == data:
                itr.next = itr.next.next
                break
            itr = itr.next
            

        
# ll = LinkedList()
# ll.insert_at_beginning(5)
# ll.insert_at_beginning(6)
# ll.insert_at_beginning(7)
# ll.insert_at_end(4)
# ll.insert_at_end(3)
# ll.insert_at_end(2)
# ll.insert_at_end(1)
# ll.insert_values(["Apple", "Orange", "Pineapple", "Grapes", "Mango"])
# ll.print()
# print("Length: ", ll.calc_length())
# ll.remove_at_index(3)
# ll.print()
# ll.insert_at_index(100,4)
# ll.print()

## TEST CASES FOR ALL EDGE CASES

# print("\n========== TEST CASES START ==========\n")

# # ---------- TC 1: Empty Linked List ----------
# print("TC 1: Print empty list")
# ll = LinkedList()
# ll.print()

# print("\nTC 2: Length of empty list")
# print("Length:", ll.calc_length())

# print("\nTC 3: Remove from empty list (expected to fail)")
# try:
#     ll.remove_at_index(0)
# except Exception as e:
#     print("Error:", e)

# # ---------- TC 2: Single Node ----------
# print("\nTC 4: Single node insert at beginning")
# ll = LinkedList()
# ll.insert_at_beginning(10)
# ll.print()

# print("\nTC 5: Remove only node")
# ll.remove_at_index(0)
# ll.print()

# print("\nTC 6: Insert at index 0 on empty list")
# ll.insert_at_index(99, 0)
# ll.print()

# # ---------- TC 3: Multiple Nodes ----------
# print("\nTC 7: Insert multiple values")
# ll = LinkedList()
# ll.insert_values([1, 2, 3, 4, 5])
# ll.print()

# print("\nTC 8: Insert at beginning")
# ll.insert_at_beginning(0)
# ll.print()

# print("\nTC 9: Insert at end")
# ll.insert_at_end(6)
# ll.print()

# print("\nTC 10: Insert in middle (index 3)")
# ll.insert_at_index(99, 3)
# ll.print()

# # ---------- TC 4: Remove Operations ----------
# print("\nTC 11: Remove from middle (index 3)")
# ll.remove_at_index(3)
# ll.print()

# print("\nTC 12: Remove last element")
# ll.remove_at_index(ll.calc_length() - 1)
# ll.print()

# print("\nTC 13: Remove with invalid index (expected to fail)")
# try:
#     ll.remove_at_index(100)
# except Exception as e:
#     print("Error:", e)

# print("\nTC 14: Remove with negative index (expected to fail)")
# try:
#     ll.remove_at_index(-1)
# except Exception as e:
#     print("Error:", e)

# # ---------- TC 5: Data Type Tests ----------
# print("\nTC 15: String values")
# ll.insert_values(["Apple", "Banana", "Mango"])
# ll.print()

# print("\nTC 16: Mixed data types")
# ll.insert_values([1, "Hello", 3.14, True])
# ll.print()

# # ---------- TC 6: Stress Test ----------
# print("\nTC 17: Large input (1000 elements)")
# ll = LinkedList()
# ll.insert_values(range(1000))
# print("Length:", ll.calc_length())

# # ---------- TC 7: Consistency ----------
# print("\nTC 18: Length consistency after operations")
# ll = LinkedList()
# ll.insert_at_beginning(1)
# ll.insert_at_end(2)
# ll.insert_at_end(3)
# ll.remove_at_index(0)
# ll.print()
# print("Length:", ll.calc_length())

# print("\n========== TEST CASES END ==========\n")

ll = LinkedList()
ll.insert_values(["banana","mango","grapes","orange"])
ll.print()
ll.insert_after_value("mango","apple") # insert apple after mango
ll.print()
ll.remove_by_value("orange") # remove orange from linked list
ll.print()
ll.remove_by_value("figs")
ll.print()
ll.remove_by_value("banana")
ll.remove_by_value("mango")
ll.remove_by_value("apple")
ll.remove_by_value("grapes")
ll.print()
