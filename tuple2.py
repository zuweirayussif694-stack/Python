my_tuple = (1, "hello", 3.14, True)
print(my_tuple)  

fruits = ("apple", "banana", "cherry")
print(fruits[0])   
print(fruits[-1])  

numbers = (1, 2, 3, 4, 5)
print(numbers[1:4])

my_tuple = (1, 2, 3)
#my_tuple[0] = 99  

tuple_a = (1, 2)
tuple_b = (3, 4)
combined = tuple_a + tuple_b
print(combined)  

my_tuple = (10, 20, 30, 20)
print(my_tuple.count(20))  
print(my_tuple.index(30))  

locations = {
    (35.68, 139.76): "Tokyo",
    (40.71, -74.00): "New York"
}
print(locations[(35.68, 139.76)])  

# Create a tuple
my_data = ("Python", 3.9, True)

# Access elements
print(my_data[0])  

my_data[1] = 4.0  