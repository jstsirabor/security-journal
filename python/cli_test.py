import argparse

if  __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check a taget host")
    parser.add_argument("target")
    parser.add_argument("port")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--timeout", type=int, default=5)
    parser.add_argument("--mode", choices=["fast", "full"], default="fast")

    args = parser.parse_args()
    print(args.target)
    print(args.port)

    if args.verbose:
        print("Verbose mode on")
    print(args.timeout)
    if args.timeout > 3:
        print("Timeout is greater than 3 seconds")
    print(args.mode)