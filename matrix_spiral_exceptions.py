"""Custom exceptions for matrix_spiral library."""


class MatrixFetchError(Exception):
    """Raised when network or HTTP errors occur during matrix fetching."""
    pass


class MatrixParseError(Exception):
    """Raised when matrix data parsing fails."""
    pass
