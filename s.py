a = {1,1,2,3,3,3,4,4}
print("Set:",a)

a.add(5)
print("Updated set:", a)

s1 = a
s2 = {3,3,4,5,7}

print("Set1:",s1, "Set2:",s2)
print("Intersection:", s1.intersection(s2))
print("Union:", s1.union(s2))
print("Symmetric Difference:", s1.symmetric_difference(s2))
print("Difference:", s1.difference(s2))
print("Difference:", s2.difference(s1))