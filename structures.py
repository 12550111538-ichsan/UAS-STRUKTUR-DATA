"""Implementasi manual tujuh struktur data untuk proyek distribusi."""
from __future__ import annotations
from typing import Any, Callable, Optional

class DynamicArray:
    def __init__(self, capacity: int = 8):
        self._capacity=max(1,capacity); self._size=0; self._data=[None]*self._capacity
    def __len__(self): return self._size
    def __iter__(self):
        for i in range(self._size): yield self._data[i]
    def __getitem__(self,i):
        if i<0: i+=self._size
        if not 0<=i<self._size: raise IndexError("indeks di luar rentang")
        return self._data[i]
    def __setitem__(self,i,v):
        if i<0: i+=self._size
        if not 0<=i<self._size: raise IndexError("indeks di luar rentang")
        self._data[i]=v
    @property
    def capacity(self): return self._capacity
    def _resize(self,n):
        data=[None]*max(1,n)
        for i in range(self._size): data[i]=self._data[i]
        self._data=data; self._capacity=len(data)
    def append(self,v):
        if self._size==self._capacity: self._resize(self._capacity*2)
        self._data[self._size]=v; self._size+=1
    def insert(self,i,v):
        if i<0: i=max(0,self._size+i)
        if i>self._size: raise IndexError("indeks insert di luar rentang")
        if self._size==self._capacity: self._resize(self._capacity*2)
        for j in range(self._size,i,-1): self._data[j]=self._data[j-1]
        self._data[i]=v; self._size+=1
    def delete(self,i):
        if i<0: i+=self._size
        if not 0<=i<self._size: raise IndexError("indeks delete di luar rentang")
        value=self._data[i]
        for j in range(i,self._size-1): self._data[j]=self._data[j+1]
        self._size-=1; self._data[self._size]=None
        if self._capacity>8 and self._size<=self._capacity//4: self._resize(max(8,self._capacity//2))
        return value
    def find_index(self,predicate):
        for i in range(self._size):
            if predicate(self._data[i]): return i
        return -1
    def remove_first(self,predicate):
        i=self.find_index(predicate)
        if i<0: return False
        self.delete(i); return True
    def update_first(self,predicate,value):
        i=self.find_index(predicate)
        if i<0: return False
        self._data[i]=value; return True
    def to_list(self): return [self._data[i] for i in range(self._size)]

class LinkedListNode:
    def __init__(self,value): self.value=value; self.next=None
class LinkedList:
    def __init__(self): self.head=None; self.tail=None; self.size=0
    def __len__(self): return self.size
    def append(self,value):
        n=LinkedListNode(value)
        if self.tail is None: self.head=self.tail=n
        else: self.tail.next=n; self.tail=n
        self.size+=1
    def prepend(self,value):
        n=LinkedListNode(value); n.next=self.head; self.head=n
        if self.tail is None: self.tail=n
        self.size+=1
    def insert(self,index,value):
        if index<0 or index>self.size: raise IndexError("indeks linked list di luar rentang")
        if index==0: self.prepend(value); return
        if index==self.size: self.append(value); return
        prev=self.head
        for _ in range(index-1): prev=prev.next
        n=LinkedListNode(value); n.next=prev.next; prev.next=n; self.size+=1
    def search(self,predicate):
        n=self.head
        while n:
            if predicate(n.value): return n.value
            n=n.next
        return None
    def delete(self,predicate):
        prev=None; n=self.head
        while n:
            if predicate(n.value):
                if prev is None: self.head=n.next
                else: prev.next=n.next
                if n is self.tail: self.tail=prev
                self.size-=1
                if self.size==0: self.head=self.tail=None
                return True
            prev,n=n,n.next
        return False
    def traverse(self):
        out=[]; n=self.head
        while n: out.append(n.value); n=n.next
        return out

class StackNode:
    def __init__(self,value,next_node=None): self.value=value; self.next=next_node
class Stack:
    def __init__(self): self.top=None; self.size=0
    def __len__(self): return self.size
    def is_empty(self): return self.top is None
    def push(self,value): self.top=StackNode(value,self.top); self.size+=1
    def pop(self):
        if self.top is None: return None
        value=self.top.value; self.top=self.top.next; self.size-=1; return value
    def peek(self): return None if self.top is None else self.top.value
    def display(self):
        out=[]; n=self.top
        while n: out.append(n.value); n=n.next
        return out

class Queue:
    def __init__(self,capacity=8): self._capacity=max(1,capacity); self._data=[None]*self._capacity; self._front=0; self._size=0
    def __len__(self): return self._size
    def is_empty(self): return self._size==0
    def _resize(self,n):
        data=[None]*n
        for i in range(self._size): data[i]=self._data[(self._front+i)%self._capacity]
        self._data=data; self._capacity=n; self._front=0
    def enqueue(self,value):
        if self._size==self._capacity: self._resize(self._capacity*2)
        self._data[(self._front+self._size)%self._capacity]=value; self._size+=1
    def dequeue(self):
        if self.is_empty(): return None
        value=self._data[self._front]; self._data[self._front]=None
        self._front=(self._front+1)%self._capacity; self._size-=1; return value
    def front(self): return None if self.is_empty() else self._data[self._front]
    def contains(self,value): return value in self.display()
    def remove(self,value):
        values=self.display()
        if value not in values: return False
        values.remove(value); self._front=0; self._size=0; self._data=[None]*self._capacity
        for item in values: self.enqueue(item)
        return True
    def display(self): return [self._data[(self._front+i)%self._capacity] for i in range(self._size)]

class BSTNode:
    def __init__(self,key,value): self.key=key; self.value=value; self.left=None; self.right=None
class BinarySearchTree:
    def __init__(self): self.root=None; self.size=0
    def insert(self,key,value):
        if self.root is None: self.root=BSTNode(key,value); self.size=1; return True
        n=self.root
        while True:
            if key==n.key: n.value=value; return False
            if key<n.key:
                if n.left is None: n.left=BSTNode(key,value); self.size+=1; return True
                n=n.left
            else:
                if n.right is None: n.right=BSTNode(key,value); self.size+=1; return True
                n=n.right
    def search(self,key):
        n=self.root
        while n:
            if key==n.key: return n.value
            n=n.left if key<n.key else n.right
        return None
    def _min_node(self,n):
        while n.left: n=n.left
        return n
    def _delete(self,n,key):
        if n is None: return None,False
        if key<n.key: n.left,deleted=self._delete(n.left,key)
        elif key>n.key: n.right,deleted=self._delete(n.right,key)
        else:
            deleted=True
            if n.left is None: return n.right,True
            if n.right is None: return n.left,True
            successor=self._min_node(n.right); n.key,n.value=successor.key,successor.value
            n.right,_=self._delete(n.right,successor.key)
        return n,deleted
    def delete(self,key):
        self.root,deleted=self._delete(self.root,key)
        if deleted: self.size-=1
        return deleted
    def _walk(self,order):
        out=[]
        def visit(n):
            if not n:return
            if order=="pre":out.append(n.key)
            visit(n.left)
            if order=="in":out.append(n.key)
            visit(n.right)
            if order=="post":out.append(n.key)
        visit(self.root); return out
    def inorder(self): return self._walk("in")
    def preorder(self): return self._walk("pre")
    def postorder(self): return self._walk("post")
    def height_and_balance(self):
        def calc(n):
            if n is None:return 0,True
            lh,lb=calc(n.left); rh,rb=calc(n.right)
            return 1+max(lh,rh),lb and rb and abs(lh-rh)<=1
        return calc(self.root)
    def ascii_tree(self):
        lines=[]
        def draw(n,prefix="",label=""):
            if n is None:return
            lines.append(f"{prefix}{label}{n.key}")
            if n.left or n.right:
                draw(n.left,prefix+"   ","L-- "); draw(n.right,prefix+"   ","R-- ")
        draw(self.root); return "\n".join(lines) if lines else "(kosong)"

class HashNode:
    def __init__(self,key,value,next_node=None): self.key=key; self.value=value; self.next=next_node
class HashTable:
    def __init__(self,capacity=8,max_load_factor=0.75):
        if max_load_factor<=0: raise ValueError("max_load_factor harus positif")
        self.capacity=max(4,capacity); self.max_load_factor=max_load_factor
        self.buckets=[None]*self.capacity; self.size=0; self.resize_count=0; self.collision_count=0
    def hash_index(self,key):
        value=0
        for char in str(key): value=(value*31+ord(char))%self.capacity
        return value
    @property
    def load_factor(self): return self.size/self.capacity
    def _insert_no_resize(self,key,value):
        i=self.hash_index(key); n=self.buckets[i]
        while n:
            if n.key==key: n.value=value; return
            n=n.next
        if self.buckets[i] is not None:self.collision_count+=1
        self.buckets[i]=HashNode(key,value,self.buckets[i]); self.size+=1
    def _resize(self,new_capacity):
        old=self.buckets; self.capacity=new_capacity; self.buckets=[None]*new_capacity
        self.size=0
        for head in old:
            n=head
            while n:self._insert_no_resize(n.key,n.value); n=n.next
        self.resize_count+=1
    def put(self,key,value):
        node=self.get_node(key)
        if node:node.value=value; return
        if (self.size+1)/self.capacity>self.max_load_factor:self._resize(self.capacity*2)
        self._insert_no_resize(key,value)
    def get_node(self,key):
        n=self.buckets[self.hash_index(key)]
        while n:
            if n.key==key:return n
            n=n.next
        return None
    def get(self,key,default=None):
        n=self.get_node(key); return n.value if n else default
    def search(self,key): return self.get(key)
    def delete(self,key):
        i=self.hash_index(key); prev=None; n=self.buckets[i]
        while n:
            if n.key==key:
                if prev is None:self.buckets[i]=n.next
                else:prev.next=n.next
                self.size-=1; return True
            prev,n=n,n.next
        return False
    def bucket_keys(self,index):
        out=[]; n=self.buckets[index]
        while n:out.append(n.key); n=n.next
        return out

class Graph:
    def __init__(self): self.adjacency={}
    def add_vertex(self,vertex):
        if vertex not in self.adjacency:self.adjacency[vertex]=DynamicArray()
    def add_edge(self,source,destination,weight=1.0,directed=False):
        self.add_vertex(source); self.add_vertex(destination)
        self.adjacency[source].append((destination,float(weight)))
        if not directed:self.adjacency[destination].append((source,float(weight)))
    def vertices(self): return list(self.adjacency)
    def bfs(self,start):
        if start not in self.adjacency:return []
        seen={start}; order=[]; q=Queue(); q.enqueue(start)
        while not q.is_empty():
            v=q.dequeue(); order.append(v)
            for neighbor,_ in self.adjacency[v]:
                if neighbor not in seen:seen.add(neighbor); q.enqueue(neighbor)
        return order
    def dfs(self,start):
        if start not in self.adjacency:return []
        seen=set(); order=[]; stack=Stack(); stack.push(start)
        while not stack.is_empty():
            v=stack.pop()
            if v in seen:continue
            seen.add(v); order.append(v)
            for neighbor,_ in reversed(self.adjacency[v].to_list()):
                if neighbor not in seen:stack.push(neighbor)
        return order
    def display(self): return {v:e.to_list() for v,e in self.adjacency.items()}
