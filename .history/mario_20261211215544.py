
def main():
    print_square(3)

def print_square(size):
    for i in range(size):
        # For each brick in row
        for j in range(size):
            print("#", end="")

        # Move to next line
        print()

main()
