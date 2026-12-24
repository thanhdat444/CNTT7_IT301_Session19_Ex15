"""Đếm số đơn theo khung giờ cho báo cáo bưu cục GHN (đã phản biện và sửa lỗi)."""

from bisect import bisect_left


def lower(a, x):
    """Số phần tử của a (đã xếp tăng dần) nhỏ hơn x."""
    lo = 0
    hi = len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper(a, x):
    """Số phần tử của a (đã xếp tăng dần) nhỏ hơn hoặc bằng x."""
    lo = 0
    hi = len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def count_between(times, start, end):
    """Số đơn có giờ tạo trong [start, end): gồm start, không gồm end."""
    if start >= end:
        return 0
    return lower(times, end) - lower(times, start)


def count_between_v2(times, start, end):
    """Giải pháp thứ hai dùng bisect_left từ thư viện chuẩn Python."""
    if start >= end:
        return 0
    return bisect_left(times, end) - bisect_left(times, start)


if __name__ == "__main__":
    times = ["07:05", "07:30", "08:45", "09:15", "10:40"]
    for start, end in [("07:00", "09:00"), ("09:00", "11:00"), ("07:30", "09:15")]:
        print(
            start, "-", end,
            "| v1:", count_between(times, start, end),
            "| v2:", count_between_v2(times, start, end),
        )
