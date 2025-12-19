import sqlite3
import random

DB_NAME = "items.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            desc TEXT
        )
    """)
    conn.commit()
    conn.close()

def random_item():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM items ORDER BY RANDOM() LIMIT 1")
    item = cursor.fetchone()
    
    conn.close()
    
    if item:
        return f"({item[0]}) - {item[1]}: {item[2]}"
    else:
        return "В базе данных нет предметов"

def delete_item(item_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    if cursor.fetchone():
        cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
        conn.commit()
        conn.close()
        return "Успешно: предмет удален"
    else:
        conn.close()
        return "Ошибка: предмет не найден"

def get_item_by_id(item_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    item = cursor.fetchone()
    
    conn.close()
    
    if item:
        return f"({item[0]}) - {item[1]}: {item[2]}"
    else:
        return "Предмет не найден"

def add_sample_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    sample_items = [
        ("Книга", "Интересная книга по программированию"),
        ("Ноутбук", "Мощный ноутбук для разработки"),
        ("Кофе", "Свежесваренный кофе"),
        ("Телефон", "Смартфон с большим экраном"),
        ("Наушники", "Беспроводные наушники")
    ]
    
    cursor.executemany("INSERT INTO items (name, desc) VALUES (?, ?)", sample_items)
    conn.commit()
    conn.close()

def main_menu():
    """Главное меню бота"""
    init_db()
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM items")
    count = cursor.fetchone()[0]
    conn.close()
    
    if count == 0:
        add_sample_data()
        print("Добавлены тестовые данные в БД")
    
    while True:
        print("\n=== Меню работы с БД ===")
        print("1. randomItem - случайный предмет")
        print("2. deleteItem - удалить предмет по ID")
        print("3. getItemByID - получить предмет по ID")
        print("4. Показать все предметы")
        print("5. Добавить предмет")
        print("0. Выход")
        
        choice = input("\nВыберите действие: ")
        
        if choice == "1":
            print("\n" + random_item())
        
        elif choice == "2":
            try:
                item_id = int(input("Введите ID предмета для удаления: "))
                print("\n" + delete_item(item_id))
            except ValueError:
                print("Ошибка: введите число")
        
        elif choice == "3":
            try:
                item_id = int(input("Введите ID предмета: "))
                print("\n" + get_item_by_id(item_id))
            except ValueError:
                print("Ошибка: введите число")
        
        elif choice == "4":
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM items")
            items = cursor.fetchall()
            conn.close()
            
            if items:
                print("\nВсе предметы в БД:")
                for item in items:
                    print(f"({item[0]}) - {item[1]}: {item[2]}")
            else:
                print("БД пуста")
        
        elif choice == "5":
            name = input("Введите название предмета: ")
            desc = input("Введите описание предмета: ")
            
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO items (name, desc) VALUES (?, ?)", (name, desc))
            conn.commit()
            conn.close()
            print("Предмет добавлен!")
        
        elif choice == "0":
            print("Выход из программы")
            break
        
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main_menu()