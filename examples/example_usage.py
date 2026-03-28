import asyncio
import sys
from matrix_spiral import get_matrix, MatrixFetchError, MatrixParseError


async def main():
    """Demonstrate library usage."""
    url = "https://raw.githubusercontent.com/avito-tech/python-trainee-assignment/main/matrix.txt"

    try:
        result = await get_matrix(url)
        print("Spiral traversal result:")
        print(result)
    except MatrixFetchError as e:
        print(f"Network error: {e}", file=sys.stderr)
        sys.exit(1)
    except MatrixParseError as e:
        print(f"Parse error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
