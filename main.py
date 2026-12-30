
import argparse
import json

from scanner.engine import fetch_response
from scanner.detector import inspect_response
from scanner.validator import validate_product_id
from scanner.reporter import generate_report


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Local SQL Injection Detection Lab"
    )

    parser.add_argument(
        "--ids",
        nargs="+",
        choices=["0", "1", "2", "3", "4", "99", "abc"],
        default=["1", "2", "3", "4", "99", "abc"],
        help="Select predefined local test inputs"
    )

    parser.add_argument(
        "--no-report",
        action="store_true",
        help="Run tests without generating a JSON report"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="SQL Injection Scanner 1.0.0"
    )

    return parser.parse_args()


def main():
    args = parse_arguments()
    results = []

    for product_id in args.ids:
        print(f"\nTesting input: {product_id}")

        response = fetch_response(product_id)
        analysis = inspect_response(response)

        analysis["test_input"] = product_id
        analysis["valid_input"] = validate_product_id(
            product_id
        )

        results.append(analysis)

        print(json.dumps(analysis, indent=4))

    print("\nScan completed.")

    if not args.no_report:
        report_path = generate_report(results)
        print(f"Report saved to: {report_path}")


if __name__ == "__main__":
    main()
