import requests


def fetch_response(product_id):
    url = "http://127.0.0.1:5000/products"

    try:
        response = requests.get(
            url,
            params={"id": product_id},
            timeout=5,
            allow_redirects=False
        )

        return response

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
        return None