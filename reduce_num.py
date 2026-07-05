def reduce(n: str) -> int:
    """
    Reduce a number recursively by summing its digits until a single digit is obtained.
    """
    total = sum(int(d) for d in n)
    if total < 10:
        return total
    else:
        return reduce(str(total))

# if __name__ == "__main__":
#     number = input("Enter a number: ")
#     result = reduce(number)
#     print(f"The reduced single digit is: {result}")

# Graph all the numbers from 1 to the specified value and their reduced single digit values as a histogram
import matplotlib.pyplot as plt

limit = input("Enter the upper limit for the range of numbers (default is 999): ")
if limit == "":
    limit = 999
else:
    limit = int(limit)

numbers = list(range(1, limit + 1))
reduced_values = [reduce(str(n)) for n in numbers]

plt.hist(reduced_values, bins=range(1, 11), align='left', rwidth=0.8)
plt.xticks(range(1, 10))
plt.xlabel('Reduced Single Digit Value')
plt.ylabel('Frequency')
plt.title(f'Histogram of Reduced Single Digit Values from 1 to {limit}')

for i in range(1, 10):
    count = reduced_values.count(i)
    plt.text(i, count, str(count), ha='center', va='bottom')

plt.show()
