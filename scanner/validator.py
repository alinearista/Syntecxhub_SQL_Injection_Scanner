def validate_product_id(product_id):
    if isinstance(product_id, bool):
        return False

    if not isinstance(product_id, (str, int)):
        return False

    value = str(product_id)

    return value.isascii() and value.isdecimal()