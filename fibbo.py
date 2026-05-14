def calc_fibbo_sum(n):
    first = 0
    second = 1
    sum = first + second
    print(first)
    print(second)
    for _ in range(3, n + 1):
        next = first + second
        first = second
        second = next
        sum = sum + next
        print(next)
    print(f"The sum of the first {n} fibonacci series is: {sum}")


calc_fibbo_sum(50)
