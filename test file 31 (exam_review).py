
#Problem 1
code = "7"
count = 4
if int(code) > 5 and count != 2:
    print(code * 2)

print(int(code) + count)

#If the integer that the string code holds is greater than 5 and the count int is not 2, then the if
#command will run, which prints out 7 twice (77). Then it will print the sum of code and count (11). 
#The operator + will add them, the operator , will separate variables.

#Problem 2
nums = [10, 15, 20, 25, 40]
kept = []
for i in range(0, 5, 2):
    if i ==0:
        continue
    kept.append(nums[i])

print(kept,kept[-2])