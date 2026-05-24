#Exercise 1: Perform Basic Set Operations
set1={"apple","banana","mango","orange"}
set1.add("grape")
print(set1)
set1.remove("banana")
print(set1)
set1.discard("mango")
print(set1)
# # Exercise 2: Union of Sets
set2={"apple",1,2,5}
set3={"mango",3,2,4}
union_set=set2 | set3
print(union_set)
# Exercise 3: Intersection of Sets
int_set= set2 & set3
print(int_set)
# Exercise 4: Difference of Sets
diff_set=set2-set3
print(diff_set)
# Exercise 5: Symmetric Difference
set4=set2.symmetric_difference(set3)
print(set4)

# Exercise 6: Add a list of Elements to a Set
l1=[1,2,3,4]
set2.update(l1)
print(set2)

# Exercise 7: Set Difference Update
set2={"apple",1,2,5}
set3={"mango",3,2,4}
set2.difference_update(set3)
print(set2)

# Exercise 8: Remove Items From Set Simultaneously
s1={1,2,3,4,5}
s2={1,2,3}
s1.difference_update({1,4,5})
print(s1)

# Exercise 9: Check Subset
# Exercise 10: Check Superset
ss1={1,2,3,4,4,5,5,6,7}
ss2={1,4,5,7}
ans=ss1.issuperset(ss2)
print(ans)
ans1=ss2.issubset(ss1)
print(ans1)

# Create a Set: Create a set named fruits containing “apple”, “banana”, “mango”, and “orange”.
# Add Element: Add “grape” to the fruits set.
# Remove Element: Remove “banana” from the fruits set.
# Discard Element: Try to discard “mango” from the fruits set.