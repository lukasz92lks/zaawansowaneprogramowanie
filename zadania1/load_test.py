import sys
import time
import requests
from concurrent.futures import ThreadPoolExecutor

API_URL = "http://127.0.0.1:8000/analyze_img"
IMAGE_URL = (
    "https://images.pexels.com/photos/7551186/"
    "pexels-photo-7551186.jpeg"
)


def send_request(i):
    start = time.perf_counter()
    response = requests.get(API_URL, params={"url": IMAGE_URL}, timeout=300)
    elapsed = time.perf_counter() - start
    print(f"#{i:>2}: {response.status_code} {response.json()} "
          f"{elapsed:.2f}s")
    return elapsed


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=n) as pool:
        times = list(pool.map(send_request, range(n)))
    total = time.perf_counter() - start
    print(f"\n{n} zapytań: łącznie {total:.2f}s, "
          f"najwolniejsze {max(times):.2f}s")


if __name__ == "__main__":
    main()
