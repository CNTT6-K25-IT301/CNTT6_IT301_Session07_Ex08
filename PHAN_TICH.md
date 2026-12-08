# PHÂN TÍCH LỖI – NÚT BÀI TRƯỚC VÀ BÀI TIẾP THEO

## 1. Phân tích vị trí current

Sau khi gọi `play_first()`:

- `current` trỏ tới node `ZM001`.

Sau khi gọi `next_song()`:

- `current` di chuyển theo liên kết `next` từ `ZM001` sang `ZM002`.

Khi gọi `prev_song()` trong mã cũ:

```python
self.current = self.current.next
```

Lệnh này tiếp tục đi theo liên kết `next`, khiến `current` chuyển từ `ZM002` sang `ZM003` thay vì lùi về `ZM001`.

## 2. Sửa hướng di chuyển của prev_song

Cần thay:

```python
self.current = self.current.next
```

bằng:

```python
self.current = self.current.prev
```

Vì `prev` là liên kết tới node đứng trước trong danh sách liên kết đôi.

## 3. Nguyên nhân AttributeError

Ở lần bấm "Bài trước" thứ hai trong mã cũ:

- `current` đang trỏ tới `ZM003`.
- `ZM003` là node cuối nên `current.next` bằng `None`.
- Lệnh `self.current = self.current.next` khiến `current` trở thành `None`.

Sau đó chương trình thực hiện:

```python
return "Đang phát: " + self.current.value
```

Do `current` bằng `None`, không thể truy cập thuộc tính `value`, dẫn đến lỗi:

```text
AttributeError: 'NoneType' object has no attribute 'value'
```

## 4. Trình phát có còn biết bài đang phát không?

Không. Sau phép gán, `current` đã trở thành `None`, nên trình phát mất con trỏ tới bài đang phát.

Phải kiểm tra điều kiện biên trước khi thay đổi `current`. Nếu đã ở đầu hoặc cuối, chương trình cần giữ nguyên con trỏ và trả về thông báo tương ứng.

## 5. Điều kiện nhận biết vị trí đầu và cuối

Chỉ sử dụng `current`:

- Đang ở bài cuối:

```python
self.current.next is None
```

- Đang ở bài đầu:

```python
self.current.prev is None
```

## 6. Trường hợp chưa phát bài nào

Với trình phát mới mở:

```python
self.current is None
```

Nếu gọi `next_song()` trong mã cũ, chương trình thực hiện:

```python
self.current = self.current.next
```

Gây lỗi:

```text
AttributeError: 'NoneType' object has no attribute 'next'
```

Cần kiểm tra `current is None` trước khi truy cập `next` hoặc `prev` và trả về:

```text
Chưa phát bài nào.
```

## 7. Lỗi trong play_first khi danh sách rỗng

Mã cũ gán:

```python
self.current = self.head
```

Khi danh sách rỗng, `head` bằng `None`, nên `current` cũng bằng `None`.

Sau đó lệnh:

```python
return "Đang phát: " + self.current.value
```

gây lỗi do truy cập `value` của `None`.

Cần kiểm tra danh sách rỗng trước và trả về:

```text
Danh sách phát đang trống.
```

## 8. Độ phức tạp thời gian

Với danh sách liên kết đôi:

- `play_first()`: O(1).
- `next_song()`: O(1).
- `prev_song()`: O(1).

Mỗi thao tác chỉ kiểm tra hoặc thay đổi một số lượng cố định các con trỏ, không cần duyệt toàn bộ danh sách.

Dù danh sách có 3 hay 3.000 bài, mỗi lần bấm nút vẫn chỉ cần số bước cố định.

Nếu sử dụng danh sách liên kết đơn:

- Đi tới bài tiếp theo: O(1), vì có con trỏ `next`.
- Đi về bài trước: O(n), vì phải duyệt từ đầu danh sách để tìm node đứng trước `current`.

Đây là lý do trình phát cần danh sách liên kết đôi để hỗ trợ điều hướng hai chiều hiệu quả.