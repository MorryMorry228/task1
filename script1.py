


def is_positive(num):
    if num > 0:
        return True
    else:
        return False


def count_positive(numbers):
    count = 0
    for i in numbers:
        if is_positive(i):
            count += 1
    return count

def count_negative(numbers):
    count = 0
    for i in numbers:
        if not is_positive(i):
            count += 1
    return count

nums = list(map(int, input().split(',')))



print(count_positive(nums))
print(count_negative(nums))