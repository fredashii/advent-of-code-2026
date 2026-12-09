def day1_part1():
    nums = []
    with open("puzzle1.txt") as puzzle:
        for line in puzzle:
            nums.append(int(line))
    freq = {}
    for num in nums:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    nums_sorted = sorted(freq, key=freq.get, reverse=True)
    for num in nums_sorted:
        print(num, ":", freq[num])
    print(nums_sorted[:3])
    return (nums_sorted[0] * nums_sorted[1] * nums_sorted[2])


print(day1_part1())