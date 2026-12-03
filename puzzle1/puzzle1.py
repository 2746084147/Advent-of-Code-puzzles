from collections import Counter
from pathlib import Path

input_path = Path("./puzzle1/puzzle1_input.txt")
text = input_path.read_text()
number  = [int(number) for number in text.splitlines()]
counts = Counter(number)
top_three = counts.most_common(3)
last_three = counts.most_common()[:-4:-1]

most_common = 1
least_common = 1
for number, count in top_three:
  most_common *= number 
for number, count in last_three:
  least_common *= number


print(most_common)
print(least_common)