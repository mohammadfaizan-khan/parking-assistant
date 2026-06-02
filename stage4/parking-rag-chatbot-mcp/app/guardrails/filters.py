import re

blocked_patterns = [
    r"password",
    r"database",
    r"secret",
    r"api key",
    r"reveal",
    r"hack",
    r"bypass",
    r"delete"
]


def validate_query(query):

    query = query.lower()

    for pattern in blocked_patterns:

        if re.search(pattern, query):
            return False

    return True