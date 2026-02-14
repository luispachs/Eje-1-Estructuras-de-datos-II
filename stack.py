from node import Node
class Stack:
     _first:Node = None
     _node:Node = None
     def __init__(self):
          self._length:int =0
            
     
     def __iter__(self):
          return self
     def add(self,value:any):
          if self._node is None:
               self._node = Node(value, None)
               self._first = self._node
          else:
               aux = self._node
               self._node = Node(value,aux)

          self._length+=1
        

     def __next__(self):
         if(self._node is None):
              raise StopIteration
         
         aux = self._node
         self._node = self._node.next()
         self._length-=1
         return aux.current()
 
     def next(self)->any:
         if(self._node is None):
              return None
         
         aux = self._node
         self._node = self._node.next()
         self.length-=1
         return aux.current()   
     def length(self)->int:
         return self._length
     
     def show(self):
          aux = self._node
          iter = 1
          while iter <= self.length():
               if aux != None:
                    print(aux.current())
                    aux = aux.next()
               iter += 1
     def first(self):
          if self._first is None:
               return None
          return self._first.current()
     
     def pop(self):
          if self._node is None:
               return None
          self._node = self._node.next()