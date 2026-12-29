class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def grade(self):
        if self.mark >= 90:
            return "A"
        elif self.mark >= 75:
            return "B"
        else:
            return "C"


# 3 students create panni list la podrom
students = [
    Student("Divya", 91),
    Student("Arun", 85),
    Student("Kumar", 72),
]

# Mark descending order la sort panrom
students.sort(key=lambda s: s.mark, reverse=True)

# Ovvoruthar name, mark, grade print panrom
for s in students:
    print(f"{s.name} - {s.mark} - {s.grade()}")
