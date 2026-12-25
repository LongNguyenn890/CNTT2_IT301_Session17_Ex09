"""Bộ sắp xếp kết quả tìm chuyến của FUTA: Merge sort ổn định tự viết."""

CRITERIA = {"giá tăng": 2, "giờ sớm": 1, "đánh giá cao": 3}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def merge_sort_by(items, key):
    """Trả list mới gồm các phần tử của items xếp tăng theo key(phần tử); ổn định; không sửa items."""
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left = merge_sort_by(items[:mid], key)
    right = merge_sort_by(items[mid:], key)
    
    result = []
    i = 0
    j = 0
    
    while len(left) > i and len(right) > j:
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[i])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def sort_trips(trips, criterion):
    """Xếp list chuyến (mã, giờ, giá, đánh giá) theo tiêu chí; trả list mới hoặc chuỗi thông báo lỗi."""
    name = normalize(criterion)
    if name not in CRITERIA:
        return f"Tiêu chí không hợp lệ: {name}"
    col = CRITERIA[name]
    if name == "đánh giá cao":
        return merge_sort_by(trips, lambda trip: -trip[col])
    return merge_sort_by(trips, lambda trip: trip[col])


def summary(trips, criterion):
    """Dòng hiển thị: "giá tăng: FT101, FT103, ..." hoặc thông báo lỗi; list rỗng in "Không có chuyến"."""
    name = normalize(criterion)
    ranked = sort_trips(trips, criterion)
    if isinstance(ranked, str):
        return ranked
    if not ranked:
        return "Không có chuyến"
    return f"{name}: {', '.join(trip[0] for trip in ranked)}"

if __name__ == "__main__":
    trips = [("FT105", "13:00", 290, 4.6), ("FT101", "05:30", 250, 4.8), ("FT108", "06:30", 290, 4.9),
             ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8), ("FT110", "10:00", 275, 4.6)]
    for criterion in ("giá tăng", "  Giờ Sớm ", "đánh giá cao", "mới nhất"):
        print(summary(trips, criterion))
    print(summary([], "giá tăng"))
    print("List gốc:", ", ".join(t[0] for t in trips))
