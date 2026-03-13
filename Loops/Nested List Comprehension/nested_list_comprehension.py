string = '0123456789'

matrix = [[j for j in string] for i in string]

for row in matrix:
    print(row)

# matrix = []
# for i in range(3):
#     matrix.append([])
#     for j in range(0, 10, 2):
#         matrix[i].append(j)
# print(matrix)

# range(10)： 从0开始，默认步长为1，生成 0 到 9。等同于 range(0, 10, 1)。
# range(3, 8)： 从3开始，到8结束（不含8），默认步长1，生成 3, 4, 5, 6, 7。
# range(start, stop, step) 函数三个参数的作用是：
#
# 0 (start)： 序列的起始值，包含在序列中。
#
# 10 (stop)： 序列的终止值，不包含在序列中。
#
# 2 (step)： 序列的步长，即每次增加多少。
#
# 所以，range(0, 10, 2) 生成的序列是：0, 2, 4, 6, 8。
# 它从0开始，每次加2，当值达到或超过10时（即10本身）就停止，因此不包含10。
