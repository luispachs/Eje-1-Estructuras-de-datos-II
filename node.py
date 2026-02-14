class Node:
    _value:any
    _next = None

    def __init__(self,value,next_val):
        self._value = value
        self._next = next_val
    
    def current(self):
        return self._value
    
    def next(self):
        return self._next
    
    def setNext(self,Node):
        self._next = Node

