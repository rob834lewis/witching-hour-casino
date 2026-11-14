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