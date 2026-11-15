PAYLINES = [
    # Horizontal
    (1, 1, 1, 1, 1),  # 1 - Middle
    (0, 0, 0, 0, 0),  # 2 - Top
    (2, 2, 2, 2, 2),  # 3 - Bottom

    # V shapes
    (0, 1, 2, 1, 0),  # 4
    (2, 1, 0, 1, 2),  # 5

    # Shallow V shapes
    (0, 0, 1, 0, 0),  # 6
    (2, 2, 1, 2, 2),  # 7
    (1, 1, 0, 1, 1),  # 8
    (1, 1, 2, 1, 1),  # 9

    # Diagonal and zigzag patterns
    (0, 1, 2, 2, 2),  # 10
    (2, 1, 0, 0, 0),  # 11
    (0, 0, 0, 1, 2),  # 12
    (2, 2, 2, 1, 0),  # 13
    (0, 1, 0, 1, 0),  # 14
    (2, 1, 2, 1, 2),  # 15
    (1, 0, 1, 0, 1),  # 16
    (1, 2, 1, 2, 1),  # 17

    # Additional patterns
    (0, 1, 1, 1, 0),  # 18
    (2, 1, 1, 1, 2),  # 19
    (1, 0, 0, 0, 1),  # 20
]

def get_middle_payline(results):
    return [row[1] for row in results]

def count_matches(payline):
    if not payline:
        return 0

    first_symbol = payline[0]
    match_count = 1

    for symbol in payline[1:]:
        if symbol == first_symbol:
            match_count += 1
        else:
            break

    return match_count

def get_payline(results, pattern):
    payline = []

    for reel, position in zip(results, pattern):
        # Your code goes here
        payline.append(reel[position])

    return payline

