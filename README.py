# A.-Plus-One-on-the-Subset
t = int(input())
for _ in range(t):
	n = int(input())
	lst = list(map(int, input().split()))
	_max = max(lst)
	_min = min(lst)
	print(_max - _min)
