"""Core functionality for fetching and processing matrices."""

import asyncio
from typing import List
import aiohttp
from aiohttp import ClientTimeout

from matrix_spiral.exceptions import MatrixFetchError, MatrixParseError


async def fetch_matrix_data(url: str, timeout_seconds: int = 30) -> str:
    """Asynchronously fetch matrix data from the given URL."""
    timeout = ClientTimeout(total=timeout_seconds)

    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as response:
                if response.status != 200:
                    raise MatrixFetchError(
                        f"HTTP {response.status} error for URL: {url}"
                    )
                return await response.text()
    except asyncio.TimeoutError as e:
        raise MatrixFetchError(f"Request timeout for URL: {url}") from e
    except aiohttp.ClientError as e:
        raise MatrixFetchError(f"Network error for URL {url}: {e}") from e
    except Exception as e:
        raise MatrixFetchError(f"Unexpected error: {e}") from e


def parse_matrix(text: str) -> List[List[int]]:
    """Parse matrix text into a 2D list of integers."""
    lines = [line.strip() for line in text.strip().split('\n') if line.strip()]
    matrix = []

    for line_num, line in enumerate(lines, 1):
        try:
            parts = [p.strip() for p in line.split(',') if p.strip()]
            if not parts:
                continue
            row = [int(part) for part in parts]
            matrix.append(row)
        except ValueError as e:
            raise MatrixParseError(
                f"Invalid number format at line {line_num}: {line}"
            ) from e

    if not matrix:
        raise MatrixParseError("Empty matrix")

    n = len(matrix)
    for i, row in enumerate(matrix):
        if len(row) != n:
            raise MatrixParseError(
                f"Matrix is not square: row {i} has length {len(row)}, expected {n}"
            )

    return matrix


def spiral_traversal_counter_clockwise(matrix: List[List[int]]) -> List[int]:
    """Traverse matrix in counter-clockwise spiral starting from top-left corner."""
    if not matrix or not matrix[0]:
        return []

    result = []
    n = len(matrix)

    left = 0
    top = 0
    right = n - 1
    bottom = n - 1

    while left <= right and top <= bottom:
        # 1. Traverse left column (top to bottom)
        for i in range(top, bottom + 1):
            result.append(matrix[i][left])

        # 2. Traverse bottom row (left+1 to right)
        if left < right:
            for i in range(left + 1, right + 1):
                result.append(matrix[bottom][i])

        # 3. Traverse right column (bottom-1 to top)
        if top < bottom:
            for i in range(bottom - 1, top - 1, -1):
                result.append(matrix[i][right])

        # 4. Traverse top row (right-1 to left+1)
        if left < right and top < bottom:
            for i in range(right - 1, left, -1):
                result.append(matrix[top][i])

        left += 1
        top += 1
        right -= 1
        bottom -= 1

    return result


async def get_matrix(url: str) -> List[int]:
    """Fetch a square matrix and return its counter-clockwise spiral traversal."""
    text = await fetch_matrix_data(url)
    matrix = parse_matrix(text)
    return spiral_traversal_counter_clockwise(matrix)
