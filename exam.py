class Stack:
    def __init__(self):
        """สร้าง Stack เปล่า"""
        self.items = []
    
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


# ========== แบบทดสอบที่ 1: โปรแกรมกลับลำดับตัวอักษร ==========
print("\n" + "=" * 60)
print("แบบทดสอบที่ 1: โปรแกรมกลับลำดับตัวอักษร")
print("=" * 60)

def reverse_text(text):
    """กลับลำดับตัวอักษรในข้อความโดยใช้ Stack"""
    stack = Stack()
    
    # Push ตัวอักษรทั้งหมดเข้า Stack
    for char in text:
        stack.push(char)
    
    # Pop ออกมาได้ลำดับกลับหลัง
    reversed_text = ""
    while not stack.is_empty():
        reversed_text += stack.pop()
    
    return reversed_text

# ทดสอบการใช้งาน
test_texts = ["HelloWorld", "Python", "Stack"]
for text_input in test_texts:
    result = reverse_text(text_input)
    print(f"ข้อความต้นฉบับ: {text_input}")
    print(f"ข้อความที่กลับลำดับแล้ว: {result}\n")


# ========== แบบทดสอบที่ 2: โปรแกรมแปลงเลขฐาน ==========
print("\n" + "=" * 60)
print("แบบทดสอบที่ 2: โปรแกรมแปลงเลขฐาน")
print("=" * 60)

def convert_to_base(number, base):
    """แปลงเลขฐาน 10 เป็นฐาน 2 หรือ 16 โดยใช้ Stack"""
    if number == 0:
        return "0"
    
    stack = Stack()
    digits = "0123456789ABCDEF"
    
    while number > 0:
        stack.push(digits[number % base])
        number //= base
    
    result = ""
    while not stack.is_empty():
        result += stack.pop()
    
    return result

# ทดสอบการใช้งาน
test_numbers = [10, 255, 64]
for number_input in test_numbers:
    binary = convert_to_base(number_input, 2)
    hexadecimal = convert_to_base(number_input, 16)
    print(f"เลขฐาน 10: {number_input}")
    print(f"เลขฐาน 2: {binary}")
    print(f"เลขฐาน 16: {hexadecimal}\n")


# ========== แบบทดสอบที่ 3: การคำนวณ Postfix Expression ==========
print("\n" + "=" * 60)
print("แบบทดสอบที่ 3: การคำนวณ Postfix Expression")
print("=" * 60)

def evaluate_postfix(expression):
    """คำนวณผลลัพธ์ของนิพจน์ Postfix"""
    stack = Stack()
    operators = {'+', '-', '*', '/', '^'}
    
    tokens = expression.split()
    
    for token in tokens:
        if token not in operators:
            # ถ้าเป็นตัวเลข ให้ push เข้า Stack
            stack.push(float(token))
        else:
            # ถ้าเป็นตัวดำเนินการ ให้ pop 2 ตัว คำนวณ และ push ผลลัพธ์
            if stack.size() < 2:
                raise ValueError("Invalid postfix expression")
            
            b = stack.pop()  # ตัวที่ 2
            a = stack.pop()  # ตัวที่ 1
            
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                if b == 0:
                    raise ValueError("Division by zero")
                result = a / b
            elif token == '^':
                result = a ** b
            
            stack.push(result)
    
    if stack.size() != 1:
        raise ValueError("Invalid postfix expression")
    
    return stack.pop()

# ทดสอบการใช้งาน
test_postfix = ["5 3 +", "10 5 -", "3 4 *", "15 3 /"]
for postfix_input in test_postfix:
    try:
        result = evaluate_postfix(postfix_input)
        print(f"Postfix: {postfix_input}")
        print(f"ผลลัพธ์: {result}\n")
    except ValueError as e:
        print(f"ข้อผิดพลาด: {e}\n")


# ========== แบบทดสอบที่ 4: การตรวจสอบ JSON string ==========
print("\n" + "=" * 60)
print("แบบทดสอบที่ 4: การตรวจสอบ JSON string")
print("=" * 60)

def check_json_string(json_str):
    """ตรวจสอบความถูกต้องของ JSON string"""
    stack = Stack()
    pairs = {'}': '{', ']': '[', ')': '('}
    
    i = 0
    while i < len(json_str):
        char = json_str[i]
        
        # ข้ามอักขระในสตริง (ระหว่าง quote)
        if char == '"':
            i += 1
            while i < len(json_str) and json_str[i] != '"':
                if json_str[i] == '\\':
                    i += 2  # ข้าม escape character
                else:
                    i += 1
            i += 1
            continue
        
        # ตรวจสอบวงเล็บเปิด
        if char in '{[(':
            stack.push(char)
        # ตรวจสอบวงเล็บปิด
        elif char in '}])':
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
        
        i += 1
    
    return stack.is_empty()

# ทดสอบการใช้งาน
json_examples = [
    '{"name": "John", "age": 30}',
    '{"items": [1, 2, 3]}',
    '{"key": "value"',  # ไม่ถูกต้อง
    '[{"a": 1}, {"b": 2}]',
]

print("ทดสอบกับตัวอย่าง:")
for json_test in json_examples:
    is_valid = check_json_string(json_test)
    print(f"JSON: {json_test}")
    print(f"ถูกต้อง: {is_valid}\n")


# ========== แบบทดสอบที่ 5: คำนวณ Infix Expression ==========
print("\n" + "=" * 60)
print("แบบทดสอบที่ 5: คำนวณ Infix Expression")
print("=" * 60)

def infix_to_postfix(expression):
    """แปลง Infix เป็น Postfix"""
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    stack = Stack()
    postfix = []
    
    i = 0
    while i < len(expression):
        char = expression[i]
        
        if char == ' ':
            i += 1
            continue
        
        # ถ้าเป็นตัวเลข (อาจมีหลายหลัก)
        if char.isdigit():
            num = ""
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                num += expression[i]
                i += 1
            postfix.append(num)
            continue
        
        # ถ้าเป็นวงเล็บเปิด
        elif char == '(':
            stack.push(char)
        
        # ถ้าเป็นวงเล็บปิด
        elif char == ')':
            while not stack.is_empty() and stack.peek() != '(':
                postfix.append(stack.pop())
            if not stack.is_empty():
                stack.pop()  # ลบวงเล็บเปิด
        
        # ถ้าเป็นตัวดำเนินการ
        elif char in precedence:
            while (not stack.is_empty() and 
                   stack.peek() != '(' and 
                   stack.peek() in precedence and 
                   precedence[stack.peek()] >= precedence[char]):
                postfix.append(stack.pop())
            stack.push(char)
        
        i += 1
    
    # ป๊อปตัวดำเนินการที่เหลือ
    while not stack.is_empty():
        postfix.append(stack.pop())
    
    return ' '.join(postfix)

def evaluate_infix(expression):
    """คำนวณผลลัพธ์ของ Infix Expression"""
    postfix = infix_to_postfix(expression)
    return evaluate_postfix(postfix)

# ทดสอบการใช้งาน
test_infix = ["5+3", "10-5", "3*4+2", "(5+3)*2"]
for infix_input in test_infix:
    try:
        postfix = infix_to_postfix(infix_input)
        result = evaluate_infix(infix_input)
        print(f"Infix: {infix_input}")
        print(f"Postfix: {postfix}")
        print(f"ผลลัพธ์: {result}\n")
    except Exception as e:
        print(f"ข้อผิดพลาด: {e}\n")

print("\n" + "=" * 60)
