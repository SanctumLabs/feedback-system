from urllib.parse import unquote


def decode_url_string(encoded_str: str) -> str:
    """
    Decode URL-encoded string, converting encoded characters back to their original form.

    Args:
        encoded_string (str): The URL-encoded string to decode

    Returns:
        str: The decoded string
    """
    return unquote(encoded_str)
