"""Implementasi ADT untuk Progres 2 - Struktur Data Kelompok 3.

Array/List digunakan pada lapisan aplikasi untuk koleksi paket. Struktur lain
di bawah dibuat manual agar operasi inti dapat dipelajari dan diuji.
"""


class NodeRiwayat:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list untuk menyimpan riwayat status paket."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def insert(self, data):
        node = NodeRiwayat(data)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1
        return node

    def search(self, predicate):
        current = self.head
        while current:
            if predicate(current.data):
                return current.data
            current = current.next
        return None

    def delete(self, predicate):
        previous = None
        current = self.head
        while current:
            if predicate(current.data):
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                self.size -= 1
                if self.size == 0:
                    self.head = self.tail = None
                return current.data
            previous, current = current, current.next
        return None

    def traversal(self):
        hasil = []
        current = self.head
        while current:
            hasil.append(current.data)
            current = current.next
        return hasil

    def __len__(self):
        return self.size


class Stack:
    """Stack berbasis linked node, menerapkan prinsip LIFO."""

    class _Node:
        def __init__(self, data, next_node=None):
            self.data = data
            self.next = next_node

    def __init__(self):
        self.top_node = None
        self.size = 0

    def push(self, data):
        self.top_node = self._Node(data, self.top_node)
        self.size += 1

    def pop(self):
        if self.top_node is None:
            return None
        data = self.top_node.data
        self.top_node = self.top_node.next
        self.size -= 1
        return data

    def peek(self):
        return None if self.top_node is None else self.top_node.data

    def display(self):
        hasil = []
        current = self.top_node
        while current:
            hasil.append(current.data)
            current = current.next
        return hasil

    def is_empty(self):
        return self.top_node is None


class Queue:
    """Queue FIFO menggunakan dua penunjuk front dan rear."""

    class _Node:
        def __init__(self, data):
            self.data = data
            self.next = None

    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self.size = 0

    def enqueue(self, data):
        node = self._Node(data)
        if self.rear_node is None:
            self.front_node = self.rear_node = node
        else:
            self.rear_node.next = node
            self.rear_node = node
        self.size += 1

    def dequeue(self):
        if self.front_node is None:
            return None
        data = self.front_node.data
        self.front_node = self.front_node.next
        self.size -= 1
        if self.front_node is None:
            self.rear_node = None
        return data

    def front(self):
        return None if self.front_node is None else self.front_node.data

    def display(self):
        hasil = []
        current = self.front_node
        while current:
            hasil.append(current.data)
            current = current.next
        return hasil

    def is_empty(self):
        return self.front_node is None


class _BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """BST dengan key string; urutan key mengikuti aturan leksikografis."""

    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, key, value):
        key = str(key)
        if self.root is None:
            self.root = _BSTNode(key, value)
            self.size = 1
            return True
        current = self.root
        while True:
            if key == current.key:
                current.value = value
                return False
            if key < current.key:
                if current.left is None:
                    current.left = _BSTNode(key, value)
                    self.size += 1
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = _BSTNode(key, value)
                    self.size += 1
                    return True
                current = current.right

    def search(self, key):
        key = str(key)
        current = self.root
        while current:
            if key == current.key:
                return current.value
            current = current.left if key < current.key else current.right
        return None

    def _min_node(self, node):
        while node.left:
            node = node.left
        return node

    def _delete(self, node, key):
        if node is None:
            return None, False
        if key < node.key:
            node.left, deleted = self._delete(node.left, key)
            return node, deleted
        if key > node.key:
            node.right, deleted = self._delete(node.right, key)
            return node, deleted
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True
        successor = self._min_node(node.right)
        node.key, node.value = successor.key, successor.value
        node.right, _ = self._delete(node.right, successor.key)
        return node, True

    def delete(self, key):
        self.root, deleted = self._delete(self.root, str(key))
        if deleted:
            self.size -= 1
        return deleted

    def preorder(self):
        hasil = []
        def visit(node):
            if node:
                hasil.append(node.key)
                visit(node.left)
                visit(node.right)
        visit(self.root)
        return hasil

    def inorder(self):
        hasil = []
        def visit(node):
            if node:
                visit(node.left)
                hasil.append(node.key)
                visit(node.right)
        visit(self.root)
        return hasil

    def postorder(self):
        hasil = []
        def visit(node):
            if node:
                visit(node.left)
                visit(node.right)
                hasil.append(node.key)
        visit(self.root)
        return hasil


class HashTable:
    """Hash table dengan separate chaining dan resizing otomatis."""

    def __init__(self, capacity=8, max_load_factor=0.75):
        if capacity < 2:
            raise ValueError("Kapasitas awal minimal 2.")
        self.capacity = capacity
        self.max_load_factor = max_load_factor
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0
        self.resize_count = 0

    def hash_function(self, key):
        text = str(key)
        nilai = 0
        for char in text:
            nilai = (nilai * 31 + ord(char)) % self.capacity
        return nilai

    @property
    def load_factor(self):
        return self.size / self.capacity

    def _insert_without_resize(self, key, value):
        index = self.hash_function(key)
        bucket = self.buckets[index]
        for posisi, (stored_key, _) in enumerate(bucket):
            if stored_key == key:
                bucket[posisi] = (key, value)
                return False
        bucket.append((key, value))
        self.size += 1
        return True

    def insert(self, key, value):
        key = str(key)
        inserted = self._insert_without_resize(key, value)
        if inserted and self.load_factor > self.max_load_factor:
            self.resize(self.capacity * 2)
        return inserted

    def search(self, key):
        key = str(key)
        index = self.hash_function(key)
        for stored_key, value in self.buckets[index]:
            if stored_key == key:
                return value
        return None

    def delete(self, key):
        key = str(key)
        index = self.hash_function(key)
        bucket = self.buckets[index]
        for posisi, (stored_key, value) in enumerate(bucket):
            if stored_key == key:
                del bucket[posisi]
                self.size -= 1
                return value
        return None

    def resize(self, new_capacity):
        old_items = []
        for bucket in self.buckets:
            old_items.extend(bucket)
        self.capacity = max(2, int(new_capacity))
        self.buckets = [[] for _ in range(self.capacity)]
        old_size = self.size
        self.size = 0
        for key, value in old_items:
            self._insert_without_resize(key, value)
        self.resize_count += 1
        assert self.size == old_size

    def collision_groups(self):
        return [list(bucket) for bucket in self.buckets if len(bucket) > 1]

    def display(self):
        return {
            index: list(bucket)
            for index, bucket in enumerate(self.buckets)
            if bucket
        }
