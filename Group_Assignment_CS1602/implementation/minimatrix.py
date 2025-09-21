# Framework for IEEE course final project
# Fan Cheng, 2022

import random
import copy

class Matrix:
	def __init__(self, data = None, dim = None, init_value = 0):
		#data为该矩阵，dim是维数，由二元元组表达；data为空则由维数构造一个全0矩阵
		if data != None:
			self.data = data
			self.dim = (len(self.data), len(self.data[0]))
		else:
			if dim == None:
				raise TypeError("data与dim不能同时为None")
			else:
				self.data = []
				self.dim = dim
				for i in range(dim[0]):
					cur = []
					for j in range(dim[1]):
						cur.append(init_value)
					self.data.append(cur)
	def shape(self):
		return self.dim
	
	def reshape(self, newdim):
		m, n = self.dim[0], self.dim[1]
		m1, n1 = newdim[0], newdim[1]
		if m1 * n1 != m * n:
			raise TypeError("新维数不合法")
		lst = self.mat_to_lst()
		new_mat = []
		for i in range(m1):
			new_mat.append(lst[i * n1:n1 + i * n1])
		return new_mat

	def mat_to_lst(self):#将矩阵元素依次取出，存储在列表中
		result = []
		for i in range(self.dim[0]):
			result.extend(self.data[i])
		return result
		
	def dot(self, other):
		result = []
		if self.dim[1] != other.dim[0]:
			raise ValueError("这两个矩阵无法进行内积")
		for i in range(self.dim[0]):
			line = []
			for j in range(other.dim[1]):
				a = 0
				for k in range(self.dim[1]):
					a += self.data[i][k] * other.data[k][j]
				line.append(a)
			result.append(line)
		return Matrix(data = result)

	def T(self):
		result = []
		for j in range(self.dim[1]):
			line = []
			for i in range(self.dim[0]):
				line.append(self.data[i][j])
			result.append(line)
		return(Matrix(data = result))

	def sum(self, axis=None):
		if axis == None:
			result = []
			a = 0
			for i in range(self.dim[0]):
				for j in range(self.dim[1]):
					a += self.data[i][j]
			result.append([a])
			return(Matrix(data = result))
		elif axis == 1:
			result = []
			for i in range(self.dim[0]):
				a = 0
				for j in range(self.dim[1]):
					a += self.data[i][j]
				result.append([a])
		elif axis == 0:
			result = []
			for j in range(self.dim[1]):
				a = 0
				for i in range(self.dim[0]):
					a += self.data[i][j]
				result.append(a)
			result = [result]
		return Matrix(data=result)		

	def copy(self):
		result = copy.deepcopy(self.data)
		return Matrix(data=result)

	def Kronecker_product_line(self, other, i1, i2):
		line = []
		for j1 in range (self.dim[1]):
			for j2 in range(other.dim[1]):
				a = self.data[i1][j1] * other.data[i2][j2]
				line.append(a)
		return line
	
	def Kronecker_product(self, other):
		result = []
		for i1 in range(self.dim[0]):
			for i2 in range(self.dim[1]):
				line = self.Kronecker_product_line(other, i1, i2)
				result.append(line)
		return Matrix(data = result)
	
	def __getitem__(self, key):
		if type(key[0]) == int:
			return(self.data[key[0]][key[1]])
		if type(key) != tuple:
			raise TypeError("键值应为tuple")
		else:
			ori_line = self.data[key[0]]
			result = []
			for line in ori_line:
				result.append(line[key[1]])
			return Matrix(data=result)

	def __setitem__(self, key, value):
		if type(key[0]) == type(0):
			self.data[key[0]][key[1]] = value
		else:
			start1 , stop1 = slice_collect(key[0], self.dim[0])
			start2 , stop2 = slice_collect(key[1], self.dim[1])
			for i in range(start1,stop1):
				for j in range(start2,stop2):
					self.data[i][j] = value.data[i - start1][j - start2]

					
	def __pow__(self,n):
		if type(n) != type(0):
			raise TypeError('n should be an integer.')
		if self.dim[0] != self.dim[1]:
			raise ValueError(f'The matrix is not a square matrix.')
		result = self.copy()
		for i in range(n - 1):
			result = result.dot(self)
		return result

	def __add__(self,other):
		if self.dim != other.dim:
			raise ValueError('The dimensions of the two matrixes are different')
		result = []
		for i in range(self.dim[0]):
			pr = []
			for j in range(self.dim[1]):
				pr.append(self.data[i][j] + other.data[i][j])
			result.append(pr)
		return Matrix(data = result)
	
	def __sub__(self,other):
		m1 = Matrix(dim = other.dim , init_value = -1)
		return self + other * m1

	def __mul__(self,other):
		if self.dim != other.dim:
			raise ValueError('The dimensions of the two matrixes are different')
		result = []
		for i in range(self.dim[0]):
			pr = []
			for j in range(self.dim[1]):
				pr.append(self.data[i][j] * other.data[i][j])
			result.append(pr)
		return Matrix(data = result)
	
	def __len__(self):
		return self.dim[0] * self.dim[1]
	
	def __str__(self):
		m1 = self.data
		m2 = [[round(x,3) for x in r]for r in m1]
		space = [1] * self.dim[1]
		for i in range(self.dim[0]):
			for j in range(self.dim[1]):
				if len(str(m2[i][j])) > space[j]:
					space[j] = len(str(m2[i][j]))
		result = []
		for i in range(self.dim[0]):
			pr = []
			for j in range(self.dim[1]):
				pr.append((' ' * (space[j] - len(str(m2[i][j]))) + str(m2[i][j])))
			result.append(pr)
		str1 = '['
		for i in range(self.dim[0]):
			str2 = '[' + ' '.join(result[i]) + ']'
			if i != self.dim[0] - 1:
				str2 += '\n '
			str1 += str2
		str1 += ']'
		return str1
	
	def det(self):
		if self.dim[0] != self.dim[1]:
			raise ValueError('It is not a square matrix.')
		A = self.copy().data
		L = self.dim[0]
		exchange = 0
		for j in range(L):
			if A[j][j] == 0:
				for r in range(j + 1,L):
					if A[r][j] != 0:
						A[j] , A[r] = A[r] , A[j]
						exchange += 1
						break
				else:
					return 0
			for i in range(j + 1,L):
				q = A[i][j] / A[j][j]
				A[i][j] = 0
				for k in range(j + 1,L):
					A[i][k] -= q * A[j][k]
		result = (-1) ** exchange
		for i in range(L):
			result *= A[i][i]
		return result
	
	def inverse(self):
		if self.det() == 0:
			raise ValueError("It does not have an inverse.")
		if (self.dim[0] != self.dim[1]):
			raise ValueError('It is not a square matrix.')
		L = self.dim[0]
		B = concatenate((self, I(L)), axis=1)
		b = B.data
		for j in range(L):
			if b[j][j] == 0:
				for i in range(j + 1, L):
					if b[i][j] != 0:
						b[i], b[j] = b[j], b[i]
						break
			for k in range(j + 1,2*L):
				b[j][k] *= 1 / b[j][j]
			b[j][j] = 1
			for i in range(L):
				if i != j and b[i][j] != 0:
					q = b[i][j]
					for k in range(2*L):
						b[i][k] -= b[j][k] * q
		return Matrix(data = [r[L:2*L] for r in b])
	
	def rank(self):
		m = self.copy()
		A = m.data
		L1 , L2 = m.dim
		i , j = 0 , 0
		while j < L2 and i < L1:
			if A[i][j] == 0:
				for r in range(i + 1,L1):
					if A[r][j] != 0:
						A[r] , A[i] = A[i] , A[r]
				else:
					j += 1
					continue
			for r in range(i + 1,L1):
				if A[r][j] != 0:
					q = A[r][j] / A[i][j]
					A[r][j] = 0
					for k in range(j + 1,L2):
						A[r][k] = round(A[r][k] - q * A[i][k],4)
			i += 1
			j += 1
		return i



def slice_collect(s,l):
    start1 = 0 if s.start == None else s.start
    stop1 = l if s.stop == None else s.stop
    return (start1,stop1)

def I(n):
	lst = [[0 for _ in range(n)] for _ in range(n)]
	for i in range(n):
		for j in range(n):
			if i == j:
				lst[i][j] = 1
	return Matrix(data=lst)

def narray(dim, init_value=1): # dim (,,,,,), init为矩阵元素初始值
	return Matrix(dim=dim,init_value=init_value)


def arange(start,end,step):
	lst1 = []
	lst2 = []
	for i in range(start,end,step):
		lst2.append(i)
	lst1.append(lst2)
	return Matrix(data=lst1)

def zeros(dim):
	return Matrix(dim=dim,init_value=0)


def zeros_like(matrix):
	return Matrix(dim=matrix.dim,init_value=0)


def ones(dim):
	return Matrix(dim=dim,init_value=1)


def ones_like(matrix):
	return Matrix(dim=matrix.dim,init_value=1)


def nrandom(dim):
    result = [[0 for _ in range(dim[1])] for _ in range(dim[0])]
    for i in range(dim[0]):
        for j in range(dim[1]):
            result[i][j] = random.random()
    return Matrix(data = result)

def nrandom_like(matrix):
	result = [[0 for _ in range(matrix.dim[0])] for _ in range(matrix.dim[1])]
	for i in range(matrix.dim[0]):
		for j in range(matrix.dim[1]):
			result[j][i] = random.random()
	return Matrix(data = result)

def concatenate(items, axis=0):
	if axis == 0:
		lst = []
		for i in range(len(items)-1):
			if items[i].dim[1] != items[i+1].dim[1]:
				raise ValueError(f"这{len(items)}个矩阵无法在行上进行拼接")
			lst += items[i].data
		lst += items[-1].data
		return Matrix(data=lst)
	else:
		for i in range(len(items)-1):
			if items[i].dim[0] != items[i+1].dim[0]:
				raise ValueError(f"这{len(items)}个矩阵无法在列上进行拼接")
		lst2 = []
		for i in range(items[0].dim[0]):
			lst1 = []
			for mat in items:
				lst1 += mat.data[i]
			lst2.append(lst1)
		return Matrix(data=lst2)

def vectorize(func):
	def F(Matrix):
		for i in range(Matrix.dim[0]):
			for j in range(Matrix.dim[1]):
				Matrix.data[i][j] = func(Matrix.data[i][j])
		return Matrix
	return F

def func(x):
	return x ** 2

@vectorize
def my_abs(x):
	if x < 0:
		return -x
	else:
	 	return x


if __name__ == "__main__":
	# __init__
	M1 = Matrix(data = [[1,2,3,4],[12,3,4,1],[12,3,1,1]])
	print(M1)
	print()

	# shape
	M2 = Matrix(dim = (3,14) , init_value = 1)
	print(M2)
	print(M1.shape())
	print(M2.shape())
	print()

	# reshape
	M3 = M1.reshape(newdim = (2,6))
	print(M3)
	print(M1.reshape(newdim = (6,2)))
	print()

	# dot
	M1 = Matrix(data = [[1,2,3],[1,4,6]])
	M2 = Matrix(data = [[4,1,3],[5,2,1],[7,1,2]])
	print(M1.dot(M2))
	print()

	# T
	print(M1.T())
	print()

	# sum
	print(M1)
	print(M1.sum(1))
	print(M1.sum(0))
	print(M1.sum())
	print()
	print()

	# Kronecker_product
	M1 = Matrix(data = [[1,2],[3,1]])
	M2 = Matrix(data = [[0,3],[2,1]])
	print(M1.Kronecker_product(M2))
	print()

	#getitem,setitem
	M = Matrix(data=[[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 0, 1]])
	print(M[1, 2])
	print(M[0:2, 1:4])
	print(M[:, :2])
	x = Matrix(data=[
						[0, 1, 2, 3],
						[4, 5, 6, 7],
						[8, 9, 0, 1]
					])
	x[1, 2] = 0
	print(x)
	x[1:, 2:] = Matrix(data=[[1, 2], [3, 4]])
	print(x)
	print()

	# pow,add,sub,mul
	print(M1)
	print(M2)
	print(pow(M1,2))
	print(M1 + M2)
	print(M1 - M2)
	print(M1 * M2)
	print()

	# len
	print(len(M1))
	print(len(x))
	print()

	#str
	print(
        Matrix(
            data=[
                [0, 1, 4, 9, 16, 25, 36, 49],
                [64, 81, 100, 121, 144, 169, 196, 225],
                [256, 289, 324, 361, 400, 441, 484, 529],
            ]
        )
    )

	# det
	print(M1.det())
	print(M2.det())

	# inverse
	print(M1.inverse())
	print(M2.inverse())

	# rank
	M = Matrix(data = [[1,1,1],[2,2,2],[3,3,3]])
	print(M.rank())
	print(M1.rank())

	# I
	print(I(5))

	# naaray
	print(narray((3,4),6))

	# arange
	print(arange(3,23,6))

	# zero
	print(zeros((2,3)))
	print(zeros_like(Matrix(dim=(3,4))))

	# one
	print(ones((2,3)))
	print(ones_like(Matrix(dim=(3,4))))

	# nrandom
	print(nrandom((2,3)))
	print(nrandom_like(Matrix(dim=(3,4))))

	# concatenate
	A = Matrix([[2,3,4],[7,8,9],[4,6,7]])
	B = Matrix([[1,4,5],[7,6,5],[0,0,0]])
	print(concatenate((A,B)))
	print(concatenate((A,B),axis=1))

	# vectorize
	def func(x):
		return x ** 2
	F = vectorize(func)
	x = Matrix([[1, 2, 3],[2, 3, 1]])
	print(F(x))

	@vectorize
	def my_abs(x):
		if x < 0:
			return -x
		else:
			return x
	y = Matrix([[-1, 1], [2, -2]])
	print(my_abs(y))
