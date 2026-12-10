"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3
INDEX_MESSAGE = "Chỉ số ngoài phạm vi"
EMPTY_MESSAGE = "Danh sách đặt cọc đang trống"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        node = Node(value)
        if self.tail is None:
            # danh sách rỗng: node mới vừa là head vừa là tail
            self.head = node
        else:
            # nối node mới vào sau tail hiện tại
            self.tail.next = node
        self.tail = node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError(INDEX_MESSAGE)
        current = self.head
        position = 0
        # đi qua index liên kết next, dừng sớm nếu hết danh sách
        while current is not None and position < index:
            current = current.next
            position += 1
        if current is None:
            raise IndexError(INDEX_MESSAGE)
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError(INDEX_MESSAGE)
        node = Node(value)

        if index == 0:
            # chèn đầu: node mới trỏ vào head cũ rồi trở thành head
            node.next = self.head
            self.head = node
            if self.tail is None:
                # danh sách đang rỗng: node mới cũng là tail
                self.tail = node
            return

        # tìm node đứng ngay trước vị trí chèn (chỉ số index - 1)
        previous = self.head
        position = 1
        while previous is not None and position < index:
            previous = previous.next
            position += 1
        if previous is None:
            raise IndexError(INDEX_MESSAGE)

        # nối node mới vào trước (node.next), rồi mới sửa previous.next để không mất phần đuôi
        node.next = previous.next
        previous.next = node
        if previous is self.tail:
            # chèn sau node cuối: tail dời sang node mới
            self.tail = node

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or self.head is None:
            raise IndexError(INDEX_MESSAGE)

        if index == 0:
            # xóa đầu: head dời sang node kế tiếp
            removed = self.head
            self.head = removed.next
            if self.head is None:
                # xóa node duy nhất: tail cũng về None
                self.tail = None
            return removed.value

        # tìm node đứng ngay trước node cần xóa (chỉ số index - 1)
        previous = self.head
        position = 1
        while previous is not None and position < index:
            previous = previous.next
            position += 1
        if previous is None or previous.next is None:
            raise IndexError(INDEX_MESSAGE)

        removed = previous.next
        previous.next = removed.next   # bỏ qua node bị xóa
        if removed is self.tail:
            # xóa node cuối: tail lùi về node đứng trước
            self.tail = previous
        return removed.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    digits = code[2:]
    is_valid = len(code) == 5 and code.startswith("KH") and all(c in "0123456789" for c in digits)
    if not is_valid:
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    # kiểm tra trùng mã bằng cách duyệt từ head
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError("Khách " + code + " đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    try:
        if "_" in text:
            raise ValueError  # int() chấp nhận "1_0", nhưng đó không phải số nguyên người dùng gõ
        position = int(text.strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")
    if position < 1 or position > largest:
        raise ValueError("Vị trí phải từ 1 đến " + str(largest))
    return position


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)   # vị trí đếm từ 1, chỉ số đếm từ 0
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    total = customers.count()
    if total == 0:
        raise ValueError(EMPTY_MESSAGE)
    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    total = customers.count()
    if total == 0:
        raise ValueError(EMPTY_MESSAGE)
    start = parse_position(start_text, total)

    # đi đến node ở vị trí start
    current = customers.head
    position = 1
    while position < start:
        current = current.next
        position += 1

    # lấy tối đa PAGE_SIZE khách liên tiếp; trang cuối có thể ít hơn
    result = []
    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1
    return result
