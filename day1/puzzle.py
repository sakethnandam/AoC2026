from collections import Counter
with open("inputs.txt", "r", encoding="utf-8") as file:
    numbers = [int(line.strip()) for line in file if line.strip()]

solution1 = 1 # set up answer for puzzle 1
solution2 = 1 # set up answer for puzzle 2

counts = Counter(numbers) # count every number in the list at once

sorted_counts_most_common = counts.most_common(3) # sort by most common

least_common_all = counts.most_common()[::-1] # sort my most common, then reverse --> gets list by least common

for number, count in sorted_counts_most_common:
    solution1*=number
print(solution1) # the answer for puzzle 1

for num, count in least_common_all[:3]:
    solution2*=num
print(solution2) # the answer for puzzle 2
