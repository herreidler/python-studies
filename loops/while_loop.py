"""Count from 0 to 4 using a condition-controlled while loop."""

def run_condition_loop() -> None:
    """Count for 0 to 4 using an explicit loop condition."""
    count = 0

    while count < 5:
        print(count)
        count +=1

def main() -> None:
    """Run the condition-controlled while loop."""
    run_condition_loop()


if __name__ == "__main__":
    main()
