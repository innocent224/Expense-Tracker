from .cli import run


def main():
    import sys
    run(sys.argv[1:])

if __name__ == "__main__":
    main()
