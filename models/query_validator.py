def validate(sql):

    blocked = [
        "drop",
        "delete",
        "truncate",
        "alter"
    ]

    if sql is None:
        return False

    for word in blocked:

        if word in sql.lower():
            return False

    return True