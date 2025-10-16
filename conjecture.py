def collatz(a):
    n = int(a)
    if n == 0:
        return [0]

    sequence = [n]
    # Use integer math and avoid prints for performance
    while n not in (1, -1):
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        sequence.append(n)

    return sequence
