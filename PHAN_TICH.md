# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| merge_sort_by | items: list, key: callable | list mới gồm các phần tử của items xếp tăng theo key(x), ổn định, không sửa items | items rỗng trả [] (list mới); items có 1 phần tử trả list mới gồm đúng phần tử đó; các phần tử có key bằng nhau giữ đúng thứ tự gốc |
| sort_trips | trips: list[tuple[str, str, int, float]], criterion: str | list mới xếp tăng theo cột giá/giờ hoặc giảm theo cột đánh giá (ổn định, không sửa trips) | Tiêu chí khác hoa/thường hoặc có khoảng trắng được chuẩn hóa; tiêu chí không hợp lệ trả chuỗi "Tiêu chí không hợp lệ: <tiêu chí chuẩn hóa>"; trips rỗng trả [] |
| summary | trips: list[tuple], criterion: str | Chuỗi "<tiêu chí chuẩn hóa>: <mã1>, <mã2>, ..." | Tiêu chí sai trả "Tiêu chí không hợp lệ: <tiêu chí chuẩn hóa>"; trips rỗng (với tiêu chí hợp lệ) trả "Không có chuyến" |

## 2. Giải thuật merge_sort_by và lưu đồ

**Các bước giải thuật:**
- B1 (Trường hợp cơ sở): Nếu len(items) <= 1, trả về list(items) (bản sao mới, không sửa list gốc).
- B2 (Chia): Tính mid = len(items) // 2; chia items thành hai nửa items[:mid] và items[mid:].
- B3 (Trị): Gọi đệ quy left = merge_sort_by(items[:mid], key) và right = merge_sort_by(items[mid:], key).
- B4 (Trộn ổn định): Khởi tạo merged = [], i = 0, j = 0. Lặp khi i < len(left) và j < len(right):
  - Nếu **key(left[i]) <= key(right[j])** thì thêm left[i] vào merged, tăng i.
  - Ngược lại thêm right[j] vào merged, tăng j.
- B5: Nối phần còn lại của left[i:] và right[j:] vào merged rồi trả về merged.

**Dòng bảo đảm tính ổn định:** Điều kiện so sánh **key(left[i]) <= key(right[j])** (dấu <= thay vì <). Khi hai phần tử bằng khóa, phần tử thuộc nửa trái (xuất hiện trước trong list gốc) luôn được lấy trước, nên thứ tự mở bán ban đầu được giữ nguyên.

**Lưu đồ:**
```text
[Bắt đầu merge_sort_by(items, key)]
        |
        v
<len(items) <= 1 ?> --(Đúng)--> [Trả về list(items)]
        | (Sai)
        v
[Chia mid = len // 2 thành left_part, right_part]
        |
        v
[Đệ quy left = merge_sort_by(left_part, key)]
[Đệ quy right = merge_sort_by(right_part, key)]
        |
        v
[Trộn: so sánh key(left[i]) <= key(right[j]) -> ưu tiên left[i]]
        |
        v
[Nối phần dư của left, right -> Trả về merged]
```

## 3. Chiều giảm mà vẫn ổn định

- **Cách đổi dấu khóa (key = lambda t: -t[3])**: Điểm càng cao thì giá trị khóa âm càng nhỏ, nên Merge sort xếp tăng theo khóa âm sẽ cho thứ tự điểm giảm dần. Khi các chuyến có cùng điểm, khóa âm vẫn bằng nhau và điều kiện <= ở bước trộn vẫn ưu tiên nửa trái -> **giữ nguyên thứ tự mở bán**.
- **Cách xếp tăng rồi đảo ngược list**: Nếu xếp tăng trước rồi đảo ngược toàn bộ list kết quả, các chuyến bằng điểm cũng bị đảo ngược vị trí -> **mất tính ổn định**.
- **Chạy tay trên 3 chuyến cùng 4.6 điểm** (thứ tự mở bán: FT105, FT103, FT110):
  - Đổi dấu khóa (-4.6, -4.6, -4.6): trộn giữ nguyên nửa trái trước -> kết quả: **FT105, FT103, FT110** (đúng).
  - Xếp tăng (FT105, FT103, FT110) rồi đảo ngược -> kết quả: **FT110, FT103, FT105** (sai thứ tự mở bán).

## 4. Cây chia và các lần trộn (giá tăng)

Dữ liệu: [FT105(290), FT101(250), FT108(290), FT103(250), FT102(310), FT110(275)]

**Cây chia:**
```text
                  [FT105(290), FT101(250), FT108(290), FT103(250), FT102(310), FT110(275)]
                                 /                                          \
            [FT105(290), FT101(250), FT108(290)]              [FT103(250), FT102(310), FT110(275)]
                  /                     \                            /                     \
           [FT105(290)]       [FT101(250), FT108(290)]        [FT103(250)]       [FT102(310), FT110(275)]
                                   /          \                                       /          \
                            [FT101(250)]  [FT108(290)]                         [FT102(310)]  [FT110(275)]
```

**Các lần trộn:**
1. Trộn [FT101(250)] + [FT108(290)] -> [FT101(250), FT108(290)]
2. Trộn [FT105(290)] + [FT101(250), FT108(290)] -> [FT101(250), FT105(290), FT108(290)] (290 <= 290 nên giữ FT105 trước FT108)
3. Trộn [FT102(310)] + [FT110(275)] -> [FT110(275), FT102(310)]
4. Trộn [FT103(250)] + [FT110(275), FT102(310)] -> [FT103(250), FT110(275), FT102(310)]
5. Trộn cuối [FT101(250), FT105(290), FT108(290)] + [FT103(250), FT110(275), FT102(310)] -> **[FT101(250), FT103(250), FT110(275), FT105(290), FT108(290), FT102(310)]** (250 <= 250 nên giữ FT101 trước FT103)

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1a (tiêu chí khác kiểu): summary(trips, "  Giờ Sớm ") | "giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105" | "giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105" |
| Bẫy 1b (tiêu chí sai khác kiểu): summary(trips, " Rẻ ") | "Tiêu chí không hợp lệ: rẻ" | "Tiêu chí không hợp lệ: rẻ" |
| Bẫy 2 (bằng nhau ở cả chiều tăng và giảm): summary(trips, "đánh giá cao") | "đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110" (ba chuyến 4.6 giữ nguyên FT105, FT103, FT110) | "đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110" |
| Bẫy 3 (không sửa list gốc): gọi sort_trips(trips, "giá tăng") rồi kiểm tra trips | trips vẫn giữ nguyên FT105, FT101, FT108, FT103, FT102, FT110 và result is not trips | trips giữ nguyên và trả list mới (result is not trips == True) |
| Bẫy 4 (rỗng và 1 chuyến): summary([], "giá tăng") và sort_trips([t0], "giá tăng") | "Không có chuyến" và [t0] là list mới | "Không có chuyến" và [t0] (list mới) |
| Bẫy 5 (dữ liệu lớn): 20.000 chuyến với sort_trips(trips, "giá tăng") | Xếp đúng thứ tự và xong trong < 2 giây | khớp 100% với thứ tự chuẩn trong 0.037 giây (< 2 giây) |

## 6. Độ phức tạp

- **Thời gian của sort_trips (Merge sort)**: **O(n log n)** ở mọi trường hợp (tốt nhất, trung bình, xấu nhất), vì cây chia có chiều cao log₂(n) và mỗi tầng trộn tốn tổng O(n).
- **Bộ nhớ phụ của sort_trips**: **O(n)** để lưu các lát cắt/mảng tạm khi chia và trộn (cộng O(log n) cho ngăn xếp đệ quy, gộp lại vẫn là O(n)).
- **Ước lượng số phép so sánh với n = 20.000**:
  - Merge sort: khoảng n * log₂(n) ≈ 20.000 * 14,29 ≈ **286.000 phép so sánh** (chạy trong vài chục mili-giây).
  - Insertion sort (trường hợp xấu nhất — dữ liệu ngược thứ tự): n * (n - 1) / 2 ≈ **200.000.000 phép so sánh** (gấp khoảng **700 lần** Merge sort, gây treo màn hình vài giây trên mùa cao điểm).
