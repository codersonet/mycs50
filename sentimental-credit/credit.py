from cs50 import get_int


def main():
    while True:
        card = get_int("Number: ")
        if card >= 0:
            break

    length = 0
    tempcard = card

    while True:
        length += 1
        tempcard //= 10
        if tempcard == 0:
            break

    if length not in (13, 15, 16):
        print("INVALID")
        return

    sum_without2 = 0
    sum_with2 = 0
    tempcard = card

    while tempcard > 0:
        # Remove and save the last digit
        mod1 = tempcard % 10
        sum_without2 += mod1
        tempcard //= 10

        # Extract the second-to-last digit
        mod2 = tempcard % 10
        mod2 *= 2
        div = mod2 // 10
        rem = mod2 % 10
        sum_with2 += div + rem

        # Remove the second-to-last digit
        tempcard //= 10

    total = sum_without2 + sum_with2

    # Check if total is not divisible by 10
    if total % 10 != 0:
        print("INVALID")
    else:
        starts = card
        while starts >= 100:
            starts //= 10

        if length == 15 and starts in (34, 37):
            print("AMEX")
        elif length == 16 and starts in (51, 52, 53, 54, 55):
            print("MASTERCARD")
        elif length in (13, 16) and starts // 10 == 4:
            print("VISA")
        else:
            print("INVALID")


if __name__ == "__main__":
    main()
