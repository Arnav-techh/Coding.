#DATA STRUCTURE

#Graph representation
class Graph:
    def __init__(self):
        self.graph = {}
        
    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []
            
    def add_edge(self, vertex1, vertex2):
        if vertex1 not in self.graph:
            self.add_vertex(vertex1)
        if vertex2 not in self.graph:
            self.add_vertex(vertex2)
            
        self.graph[vertex1].append(vertex2)
        self.graph[vertex2].append(vertex1)
        
    def remove_vertex(self, vertex):
        if vertex in self.graph:
            for other_vertex in self.graph[vertex]:
                self.graph[other_vertex].remove(vertex)
            del self.graph[vertex]
            
    def remove_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:
            if vertex2 in self.graph[vertex1]:
                self.graph[vertex1].remove(vertex2)
            if vertex1 in self.graph[vertex2]:
                self.graph[vertex2].remove(vertex1)
                
    def get_vertices(self):
        return list(self.graph.keys())

    def get_edges(self):
        edges = []
        for vertex in self.graph:
            for neighbor in self.graph[vertex]:
                if {neighbor, vertex} not in edges:
                    edges.append({vertex, neighbor})
        return edges

    def __str__(self):
        return str(self.graph)
    
g = Graph()
g.add_vertex(1)
g.add_vertex(2)
g.add_vertex(3)
g.add_edge(1, 2)
g.add_edge(1, 3)
g.add_edge(2, 3)

print("Graph vertices:", g.get_vertices())
print("Graph edges:", g.get_edges())
print("Graph after adding edges and vertices:\n", g)

g.remove_vertex(3)
g.remove_edge(1, 2)

print("\nGraph vertices:", g.get_vertices())
print("Graph edges:", g.get_edges())
print("Graph after removing edges and vertices:\n", g)



#DOUBLY LINKLIST
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
    
node1 = Node(3)
node2 = Node(5)
node3 = Node(13)
node4 = Node(2)

node1.next = node2

node2.prev = node1
node2.next = node3

node3.prev = node2
node3.next = node4

node4.prev = node3

print("\nTraversing forward:")
currentNode = node1
while currentNode:
    print(currentNode.data, end=" -> ")
    currentNode = currentNode.next
print("null")

print("\nTraversing backward:")
currentNode = node4
while currentNode:
    print(currentNode.data, end=" -> ")
    currentNode = currentNode.prev
print("null")


#singly Linked List

class node:
    def __init__(self,data):
        self.data = data
        self.ref  = None
        
class LinkedList:
    def __init__(self):
        self.head = None
    
    def print_LL(self):
        if self.head is None:
            print("linked list is empty!")
        else:
            n = self.head
            while n is not None:
                print(n.data)
                n = n.ref
        
    def add_begin(self,data):
        new_node = node(data)
        new_node.ref = self.head
        self.head = new_node
            
LL1 = LinkedList()
LL1.add_begin(10)
LL1.add_begin(20)
LL1.print_LL()




#QUEUE

class Queue:     
    def __init__(self):
        self.queue = []
        
    def enqueue(self, item):
        self.queue.append(item)


    def dequeue(self):
        if self.isEmpty():
            print("queue is empty!")
        else:
            self.queue.pop(0)


    def isEmpty(self):
        if(len(self.queue)==0):
            return True
        return False


    def front(self):
        if self.isEmpty():
            print("queue is empty!")
        else:
            return self.queue[0]


q1 = Queue()
q2 = Queue()
q1.enqueue(5)
q1.enqueue(10)
q1.enqueue(15)
q1.dequeue()
print(q1.queue)
print(q2.queue)
print(q1.front) 



#stack
def push(num,n):
    num.append(n)
    return num

def pop(num):
    if isEmpty(num):
        print("stack is empty")
        return False
    else:
        num.pop()
        return num
    
def isEmpty(num):
    if not num:
        return True
    else:
        return False
num = []
push(num,1)
push(num,2)
push(num,3)
pop(num)
pop(num)
pop(num)
pop(num)
print(num)



#bubble sort
class BubbleSort:
    def __init__(self, data):
        self.data = data
    
    def sort(self):
        n = len(self.data)
        for i in range(n):
            swapped = False
            for j in range(0, n-i-1):
                if self.data[j] > self.data[j+1]:
                    self.data[j], self.data[j+1] = self.data[j+1], self.data[j]
                    swapped = True
            if not swapped:
                break   
                
    def get_sorted_data(self):
        return self.data

data = [12,65,76,98,42,32,87]
sorter = BubbleSort(data)
sorter.sort()
print("Sorted data:", sorter.get_sorted_data())  




#insertion sort 
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

arr = [12, 11, 13, 5, 6]
sorted_arr = insertion_sort(arr)
print("Sorted data is:", sorted_arr)






#merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    return merge(left_sorted, right_sorted)

def merge(left, right):
    sorted_array = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_array.append(left[i])
            i += 1
        else:
            sorted_array.append(right[j])
            j += 1

    while i < len(left):
        sorted_array.append(left[i])
        i += 1

    while j < len(right):
        sorted_array.append(right[j])
        j += 1

    return sorted_array

arr = [43,54,87,87,32,54,67]
sorted_arr = merge_sort(arr)
print("Sorted data:", sorted_arr)






#quick sort
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return quicksort(left) + middle + quicksort(right)

arr = [3, 6, 8, 10, 1, 2, 1]
print("sorted data:", quicksort(arr))





#selection sort 
class SelectionSort:
    def __init__(self, data):
        self.data = data

    def sort(self):
        n = len(self.data)
        for i in range(n):
            min_index = i
            for j in range(i + 1, n):
                if self.data[j] < self.data[min_index]:
                    min_index = j
            self.data[i], self.data[min_index] = self.data[min_index], self.data[i]

    def get_sorted_data(self):
        return self.data

data = [64, 25, 12, 22, 11]
sorter = SelectionSort(data)
sorter.sort()
sorted_data = sorter.get_sorted_data()
print("Sorted data:", sorted_data)





#deletion in tree
class Node:
    def __init__(self, item):
        self.left = None
        self.right = None
        self.val = item
        
def inorder(root):
    if root:
        inorder(root.left)
        print(str(root.val) + ">", end='')
        inorder(root.right)

def preorder(root):
    if root:
        print(str(root.val) + ">", end='')
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(str(root.val) + ">", end='')

        
def deleteTree(root):
    if root:
        deleteTree(root.left)
        deleteTree(root.right)
        print("Deleting Node:", root.val)
        del root
        
root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)
print("inorder traversal: ", end='')
inorder(root)
print("\npreorder traversal: ", end='')
preorder(root)
print("\npostorder traversal: ", end='')
postorder(root)
print("\n")
deleteTree(root)






#insertion in tree
class Tree:
    def __init__(self,val=None):
        self.value = val
       
        if self.value:
            self.left = Tree()
            self.right = Tree()
        else:
            self.left = None
            self.right = None
    
    def isempty(self):
        return (self.value == None)
    
    def insert(self,data):
      
        if self.isempty():
            self.value = data
            self.left = Tree()
            self.right = Tree()
            print("{} is inserted successfully".format(self.value))
       
        elif data < self.value:
            self.left.insert(data)
            return
       
        elif data > self.value:
            self.right.insert(data)
            
        elif data == self.value:
            return
        
def print_tree(root, level=0, label="."):
    print(" " * (level*4) + label + ": " + str(root.value))
    if root.left is not None:
        print_tree(root.left, level + 1, "L")
    if root.right is not None:
        print_tree(root.right, level + 1, "R")
        
t = Tree(16)
t.insert(12)
t.insert(18)
t.insert(10)
t.insert(13)
t.insert(17)
t.insert(23)
t.insert(15)
print_tree(t)




#tree traversal
class Node:
    def __init__(self, item):
        self.left = None
        self.right = None
        self.val = item
        
def inorder(root):
    if root:
        inorder(root.left)
        print(str(root.val) + ">", end='')
        inorder(root.right)

def preorder(root):
    if root:
        print(str(root.val) + ">", end='')
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(str(root.val) + ">", end='')

root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)
print("inorder traversal: ", end='')
inorder(root)
print("\npreorder traversal: ", end='')
preorder(root)
print("\npostorder traversal: ", end='')
postorder(root)






#Max Heap
from heapq import heapify, heappush, heappop
heap = []
heapify(heap)

heappush(heap,-1 * 5)
heappush(heap,-1 * 6)
heappush(heap,-1 * 7)
heappush(heap,-1 * 8)
heappush(heap,-1 * 9)
heappush(heap,-1 * 10)

print("head value of heap:"+str(-1 * heap[0]))

print("heap elements:")
for i in heap:
    print(-1 * i, end = ' ')
print("\n")

element = heappop(heap)

print("heap elements:")
for i in heap:
    print(-1 * i, end = ' ')





#Min Heap
from heapq import heapify, heappush, heappop

heap = []
heapify(heap)
 
heappush(heap, 5)
heappush(heap, 6)
heappush(heap, 7)
heappush(heap, 8)
heappush(heap, 9)
heappush(heap, 10)

print("head value of heap: "+str(heap[0]))
print("heap elements:")
for i in heap:
    print(i, end = ' ')
print("\n")
    
element = heappop(heap)

print("heap elements:")
for i in heap:
    print(i, end = ' ')





