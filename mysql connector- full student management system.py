#  SQLite – Student Management System (Short Version).

import sqlite3


class StudentManager:
    def __init__(self, db="students.db"):
        self.conn = sqlite3.connect(db)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        """Create students table."""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                roll_no INTEGER UNIQUE,
                marks REAL
            )
        """)
        self.conn.commit()

    def add_student(self, name, roll_no, marks):
        """Add a new student."""
        try:
            self.cursor.execute("INSERT INTO students (name, roll_no, marks) VALUES (?, ?, ?)",
                                (name, roll_no, marks))
            self.conn.commit()
            print(f"✓ Added: {name}")
        except sqlite3.IntegrityError:
            print(f"✗ Roll no {roll_no} already exists!")

    def view_students(self):
        """Display all students."""
        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()
        if rows:
            print("\n{:<5} {:<15} {:<10} {:<8}".format("ID", "Name", "Roll No", "Marks"))
            print("-" * 40)
            for row in rows:
                print("{:<5} {:<15} {:<10} {:<8}".format(*row))
        else:
            print("No students found!")

    def update_marks(self, roll_no, marks):
        """Update student marks."""
        self.cursor.execute("UPDATE students SET marks=? WHERE roll_no=?", (marks, roll_no))
        self.conn.commit()
        print(f"✓ Updated marks for roll no {roll_no}")

    def delete_student(self, roll_no):
        """Delete a student."""
        self.cursor.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))
        self.conn.commit()
        print(f"✓ Deleted student with roll no {roll_no}")

    def close(self):
        self.conn.close()


def main():
    mgr = StudentManager()

    # Demo operations
    print("=== Student Management System ===\n")

    mgr.add_student("Amit", 101, 85.5)
    mgr.add_student("Bhavna", 102, 92.0)
    mgr.add_student("Chirag", 103, 78.5)

    mgr.view_students()

    mgr.update_marks(101, 88.0)
    print()
    mgr.view_students()

    mgr.delete_student(102)
    print()
    mgr.view_students()

    mgr.close()


if __name__ == "__main__":
    main()