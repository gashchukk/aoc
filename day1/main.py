from collections import Counter

def product(nums):
    res = 1
    for num in nums:
        res *= num
    return res

def most_common_three(text):
    nums = Counter(text).most_common()[-3:]
    return product(nums)

def least_common_three(text):
    nums = Counter(text).most_common()[:3]
    return product(nums)

def main():
    with open('input.txt', 'r') as file:
        text = file.read()
        text = text.split('\n')
        text = list(map(int, text))
        print(most_common_three(text))
        print(least_common_three(text))

if __name__ == "__main__":
    main()
