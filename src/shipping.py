import json
import sys


def fee(total: float):
    return 0 if total >= 50 else 5


if __name__ == '__main__':
    print(json.dumps(fee(json.load(sys.stdin))))
