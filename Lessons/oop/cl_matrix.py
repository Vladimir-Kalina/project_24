class Matrix:
    def __init__(self, data):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])
    
    def print_matrix(self):
        for row in self.data:
            for element in row:
                print(element, end=' ')
            print()
    
    def __getitem__(self, indices):
        i, j = indices
        return self.data[i][j]
    
    def __add__(self, other):
        result = []
        for i in range(self.rows):
            new_row = []
            for j in range(self.cols):
                x = self.data[i][j] + other.data[i][j]
                new_row.append(x)
            result.append(new_row)
        return Matrix(result)
    
    def __mul__(self, other):
        if isinstance(other, (int, float)):
            result = []
            for i in range(self.rows):
                new_row = []
                for j in range(self.cols):
                    new_row.append(self.data[i][j] * other)
                result.append(new_row)
            return Matrix(result)
        
        elif isinstance(other, Matrix):
            if self.cols != other.rows:
                raise ValueError("incompatible matrix sizes")
            result = []
            for i in range(self.rows):
                new_row = []
                for j in range(other.cols):
                    total = 0
                    for k in range(self.cols):
                        total += self.data[i][k] * other.data[k][j]
                    new_row.append(total)
                result.append(new_row)
            return Matrix(result)
        return NotImplemented
    
    