"""Tra số hiệu bưu gửi EMS của Bưu điện Việt Nam (VNPost): list xếp sẵn + tìm kiếm nhị phân và set; đo thời gian, bộ nhớ."""
from bisect import bisect_left
import random
import sys
import timeit
import re


def make_codes():
    """Có sẵn. Dữ liệu mẫu: các số hiệu đang lưu kho, đã xếp tăng dần."""
    return ["EE100200301VN", "EE100200315VN", "EE100200342VN", "EE100200388VN", "EE100200410VN",
            "EE100200457VN", "EE100200493VN", "EE100200520VN"]


def check_code(text):
    """Số hiệu dạng EE + 9 chữ số + VN (không phân biệt hoa thường); trả chuỗi viết hoa."""
    code = text.strip().upper()

    if not re.fullmatch(r"EE\d{9}VN", code):
        raise ValueError("Số hiệu phải có dạng EE, 9 chữ số, VN")

    return code
def merge_sort(items):
    """Sắp xếp danh sách bằng thuật toán trộn."""
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def binary_search(codes, code, low, high):
    """Tìm vị trí chèn và trạng thái tồn tại bằng tìm kiếm nhị phân."""
    if low > high:
        return low, False

    mid = (low + high) // 2

    if codes[mid] == code:
        return mid, True

    if codes[mid] < code:
        return binary_search(codes, code, mid + 1, high)

    return binary_search(codes, code, low, mid - 1)

class Tracker:
    """Kho bưu gửi: codes là list luôn xếp tăng dần, code_set là set cùng nội dung (hai cấu trúc luôn khớp)."""

    def __init__(self, codes=()):
        self.codes = []
        self.code_set = set()

        for text in codes:
            code = check_code(text)
            self.code_set.add(code)

        self.codes = merge_sort(list(self.code_set))

    def has_list(self, code):
        """Kiểm tra tồn tại bằng tìm kiếm nhị phân."""
        index, found = binary_search(
            self.codes, code, 0, len(self.codes) - 1
        )
        return found

    def has_set(self, code):
        """Kiểm tra tồn tại bằng set."""
        return code in self.code_set

    def add(self, text):
        """Nhận bưu gửi, trả về số hiệu và vị trí."""
        code = check_code(text)

        if self.has_set(code):
            raise ValueError(f"Số hiệu đã có: {code}")

        index, found = binary_search(
            self.codes, code, 0, len(self.codes) - 1
        )

        self.codes.insert(index, code)
        self.code_set.add(code)

        return code, index

    def deliver(self, text):
        """Phát xong và xóa khỏi cả hai cấu trúc."""
        code = check_code(text)

        index, found = binary_search(
            self.codes, code, 0, len(self.codes) - 1
        )

        if not found:
            raise ValueError(f"Không có số hiệu: {code}")

        self.codes.pop(index)
        self.code_set.remove(code)

        return code

    def batch(self, text):
        """Kiểm tra nhiều số hiệu theo thứ tự nhập."""
        raw_codes = text.replace(",", " ").split()

        if not raw_codes:
            raise ValueError("Chưa nhập số hiệu nào")

        codes = [check_code(item) for item in raw_codes]

        existing = []
        missing = []

        for code in codes:
            if self.has_list(code):
                existing.append(code)
            else:
                missing.append(code)

        return existing, missing


def benchmark(sizes=(100000, 200000, 400000), queries=20000):
    """Đo thời gian và bộ nhớ của list và set."""
    rng = random.Random(20)
    table = []

    for n in sizes:
        # Tạo dữ liệu ngẫu nhiên không trùng nhau.
        numbers = rng.sample(range(10 ** 9), n)
        codes = ["EE%09dVN" % number for number in numbers]
        codes = merge_sort(codes)

        code_set = set(codes)

        # Tạo cùng một danh sách truy vấn cho hai cách tìm.
        test_codes = [
            codes[rng.randrange(n)] if i % 2 == 0
            else "EE%09dVN" % rng.randrange(10 ** 9)
            for i in range(queries)
        ]

        tracker = Tracker()
        tracker.codes = codes
        tracker.code_set = code_set

        # Đo thời gian tìm kiếm nhị phân.
        list_time = timeit.timeit(
            lambda: [tracker.has_list(code) for code in test_codes],
            number=1
        )

        # Đo thời gian tìm kiếm bằng set.
        set_time = timeit.timeit(
            lambda: [tracker.has_set(code) for code in test_codes],
            number=1
        )

        # Đo dung lượng hai cấu trúc.
        list_kb = sys.getsizeof(codes) / 1024
        set_kb = sys.getsizeof(code_set) / 1024

        table.append((
            n,
            list_time * 1000,
            set_time * 1000,
            list_kb,
            set_kb
        ))

    return table
