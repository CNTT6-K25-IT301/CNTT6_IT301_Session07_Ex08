
class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Player:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add_last(self, code):
        # Thêm bài vào cuối danh sách
        node = Node(code)

        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def play_first(self):
        # Kiểm tra danh sách rỗng
        if self.head is None:
            return "Danh sách phát đang trống."

        # Bắt đầu phát từ bài đầu tiên
        self.current = self.head

        return "Đang phát: " + self.current.value

    def next_song(self):
        # Chưa phát bài nào
        if self.current is None:
            return "Chưa phát bài nào."

        # Đang ở bài cuối
        if self.current.next is None:
            return "Đã ở bài cuối, không thể chuyển tiếp."

        # Chuyển sang bài tiếp theo
        self.current = self.current.next

        return "Đang phát: " + self.current.value

    def prev_song(self):
        # Chưa phát bài nào
        if self.current is None:
            return "Chưa phát bài nào."

        # Đang ở bài đầu
        if self.current.prev is None:
            return "Đã ở bài đầu, không thể lùi."

        # Chuyển về bài trước
        self.current = self.current.prev

        return "Đang phát: " + self.current.value


# =====================================
# CHƯƠNG TRÌNH CHẠY THỬ
# =====================================

player = Player()

for code in ["ZM001", "ZM002", "ZM003"]:
    player.add_last(code)

print(player.play_first())
print(player.next_song())
print(player.prev_song())
print(player.prev_song())
print(player.next_song())
print(player.next_song())
print(player.next_song())
print(player.next_song())

print("Bài đang phát:", player.current.value)

# Trình phát mới mở, chưa có bài
new_player = Player()

print(new_player.next_song())
print(new_player.play_first())
