#Python sets

raw_logs = ["192.168.1.1", "10.0.0.1", "192.168.1.1"]
#This is a list, using brackets

unique_ips = {"192.168.1.1", "10.0.0.1"}
#This is a set, using curly braces, this will filter only distinct values

my_set = {"apple", "banana", "cherry"}

print(type(my_set))
#This will print out the type of variable it is, in this case a set:
#<class 'set'>

my_list = [1, 2, 2, 3]
unique_list = set(my_list)
#We can convert lists to sets, filtering out duplicates

#A lot of times, we get raw log stream that has many duplicates, we can use sets to filter
#out the duplicates and get only unique values, which is important for analysis and reporting
#If our raw_logs list had thousands of entries with many duplicates, we can can use the set()
#function to make it easier for us.

#Elements in a set are unordered, we cannot access a specific index by position. If we tried to run
# element = unique_ips[0], we would get an error. We can iterate through the set using a for loop,
#printing out every entry and we can check if the data is in the set using 'in' for example:

if "apple" in my_set:
    print("Apple is in the set")
else: 
    print("Apple is not in the set")


def find_duplicates(numbers):
    seen = set()
    duplicates = set()

    for num in numbers:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)

data = [1, 2, 3, 4, 5, 2, 3, 6, 7, 8, 1, 9, 10, 5, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
print(find_duplicates(data))

names = ["Alice", "Bob", "Charlie", "Alice", "David", "Bob"]

a = 0
for a in range(len(data)):
    b = a + 1
    while b < len(data):
        if data[a] == data[b]:
            del data[b]
        else:
            b = b + 1
print(data)

a = 0
for a in range(len(names)):
    b = a + 1
    while b < len(names):
        if names[a] == names[b]:
            del names[b]
        else:
            b = b + 1
print(names)