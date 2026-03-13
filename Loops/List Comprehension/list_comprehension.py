starting_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
my_inefficient_list = []

for i in starting_numbers:
    my_inefficient_list.append(i + 10)

print(my_inefficient_list)

my_efficient_list = [i + 10 for i in my_inefficient_list]
print(my_efficient_list)

# string = "hello world"
# str_list = []
# for char in string:
#     str_list.append(char)
# print(str_list)
