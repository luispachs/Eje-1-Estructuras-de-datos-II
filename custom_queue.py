from node import Node
class CustomQueue:
    _first:Node|None = None
    _last:Node|None = None
    

    def __init__(self):
        self._length:int = 0

    def __iter__(self):
        return self

    def add(self,value:any):
        self._length+=1
        if self._first is None:
            self._first = Node(value,None)
            self._last = self._first
        else:
            newNode = Node(value,None)
            self._last.setNext(newNode)
            self._last = newNode
    
    def __next__(self):
         aux = self._first
         if self._first is None:
            raise StopIteration
         value = self._first.current()
         self._first = aux.next()
         self._length -= 1
         return value
    
    def next(self)->any:
         aux = self._first
         if self._first is None:
            return None
         value = self._first.current()
         self._first = aux.next()
         self._length -= 1
         return value    
    def length(self)->int:
         return self._length
    
    def show(self):
        aux = self._first
        iter = 1
        while iter <= self.length():
            if aux != None:
                print(aux.current())
                aux = aux.next()
            iter += 1
