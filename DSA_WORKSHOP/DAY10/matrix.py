class Graph:
    def __init__(self,vertices):
        #number of vertices
        self.v =vertices
        #create adjacency matrix with all 0s
        self.matrix = [ [0 for _ in range(vertices)] for _ in range(vertices)]

        ##Add edge between two vertices

       #Display matrix
    def display (self):
        for row in self.matrix:
            print(row)


    def add_edge(self,u,v):
        self.matrix[u][v] =1
        self.matrix[v][u] =1


    def remove_edge(self,u,v):
        self.matrix[u][v] =0
        self.matrix[v][u] =0



g =Graph(4)

g.add_edge(0,1)
g.add_edge(0,2)
g.add_edge(1,3)
g.add_edge(2,3)
g.add_edge(0,1)
g.display() 
