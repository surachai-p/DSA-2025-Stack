class Stack:
    def __init__(self):
        """สร้าง Stack เปล่า"""
        self.items = []     # ใช้ list เก็บข้อมูลใน Stack
    
    def is_empty(self):
        """ตรวจสอบว่า Stack ว่างหรือไม่"""
        return len(self.items) == 0
    
    def push(self, item):
        """เพิ่มข้อมูลเข้า Stack"""
        self.items.append(item)
    
    def pop(self):
        """นำข้อมูลออกจาก Stack"""
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("Stack is empty")
    
    def peek(self):
        """ดูข้อมูลที่อยู่บนสุดของ Stack"""
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("Stack is empty")
    
    def size(self):
        """ดูขนาดของ Stack"""
        return len(self.items)


# แบบฝึกหัดที่ 1: การจัดการ Stack พื้นฐาน
print("=" * 50)
print("แบบฝึกหัดที่ 1: การจัดการ Stack พื้นฐาน")
print("=" * 50)

# สร้าง Stack ใหม่
stack = Stack()

# 1. push ข้อมูล 5 ตัว
print("\n1. Push ข้อมูล 5 ตัว:")
stack.push(10)
stack.push(20)
stack.push(30)
stack.push(40)
stack.push(50)
print(f"Stack หลัง push: {stack.items}")

# 2. แสดงข้อมูลบนสุด
print("\n2. แสดงข้อมูลบนสุด (Peek):")
print(f"ข้อมูลบนสุด: {stack.peek()}")

# 3. Pop ข้อมูลออก 3 ตัว
print("\n3. Pop ข้อมูลออก 3 ตัว:")
print(f"Pop ครั้งที่ 1: {stack.pop()}")
print(f"Pop ครั้งที่ 2: {stack.pop()}")
print(f"Pop ครั้งที่ 3: {stack.pop()}")

# 4. แสดงข้อมูลที่เหลือ
print("\n4. แสดงข้อมูลที่เหลือใน Stack:")
print(f"Stack หลัง pop: {stack.items}")
print(f"ขนาดของ Stack: {stack.size()}")

print("\n" + "=" * 50)
