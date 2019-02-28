def count(x, ls):
	c = 0
	for n in range(len(ls)):
		if x == ls[n]:
			c += 1
	return c

def unique(ls):
	new_list = []
	for m in range(len(ls)):   
		if count(ls[m],ls) == 1:
			new_list.append(ls[m])
	return new_list

def uniqueValues(aDict):
	"""
	aDict: a dictionary. 
	This function takes in a dictionary and returns a list.
	"""
	values = aDict.values()
	new_values = unique(values)
	keys = aDict.keys()
	L = []
	for i in keys:
		if count(aDict[i],new_values) == 1:
			L.append(i)
			L.sort
	return L

print(uniqueValues({5: 2, 0: 9, 1: 1, 2: 7, 3: 3, 6: 5, 7: 8, 9: 10, 10: 0}))  # [0, 1, 2, 3, 5, 6, 7, 9, 10]