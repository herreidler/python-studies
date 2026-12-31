"""Count from 0 to 4 using a while loop and break statement."""

def main():
    """Run a break-controlled while True loop."""
    count = 0

    while True:
        print(count)
        count += 1
        if count >= 5:
            break

if __name__ == "__main__":
    main()
