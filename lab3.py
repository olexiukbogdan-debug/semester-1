# Лямбда-функція для форматування ціни у формат ххх.ххгрн
format_price = lambda price: f"{price:.2f}грн"

# Каталог товарів (список словників)
products = [
    {"id": 1, "name": "Ноутбук", "price": 25000.0, "stock": 5},
    {"id": 2, "name": "Мишка", "price": 550.5, "stock": 10},
    {"id": 3, "name": "Клавіатура", "price": 1200.0, "stock": 7},
]

cart = []
ADMIN_PASSWORD = "1234"


def show_catalog():
    print("\n--- КАТАЛОГ ТОВАРІВ ---")
    # filter + lambda: показуємо лише товари, які є в наявності
    available = filter(lambda p: p["stock"] > 0, products)
    for p in available:
        print(f"{p['id']}. {p['name']} — {format_price(p['price'])}")


def add_to_cart():
    show_catalog()
    pid = int(input("Введіть ID товару: "))
    qty = int(input("Введіть кількість: "))

    # Пошук товару за ID через filter + lambda
    found = list(filter(lambda p: p["id"] == pid, products))
    if not found:
        print("Товар не знайдено.")
        return

    product = found[0]
    if product["stock"] >= qty and qty > 0:
        cart.append({"product": product, "qty": qty})
        print("Товар додано в кошик!")
    else:
        print("Недостатньо товару на складі.")


def remove_from_cart():
    if not cart:
        print("Кошик порожній.")
        return

    print("\n--- ВАШ КОШИК ---")
    for i, item in enumerate(cart):
        print(f"{i + 1}. {item['product']['name']} — {item['qty']} шт.")

    idx = int(input("Введіть номер товару для видалення: ")) - 1
    if 0 <= idx < len(cart):
        cart.pop(idx)
        print("Товар видалено з кошика!")
    else:
        print("Невірний номер.")


def buy_cart():
    if not cart:
        print("Кошик порожній.")
        return

    # map + lambda для підрахунку загальної вартості
    total = sum(map(lambda item: item["product"]["price"] * item["qty"], cart))

    # Списуємо куплену кількість зі складу
    for item in cart:
        item["product"]["stock"] -= item["qty"]

    print(f"Покупка успішна! До сплати: {format_price(total)}")
    cart.clear()


def admin_panel():
    pwd = input("Введіть пароль адміністратора (1234): ")
    if pwd == ADMIN_PASSWORD:
        print("\n--- ЗАЛИШКИ НА СКЛАДІ ---")
        for p in products:
            print(f"{p['id']}. {p['name']} | Ціна: {format_price(p['price'])} | Залишок: {p['stock']} шт.")
    else:
        print("Невірний пароль!")


# --- ГОЛОВНИЙ ЦИКЛ ПРОГРАМИ ---
while True:
    print("\n=== МІНІ-МАГАЗИН ===")
    print("1. Переглянути каталог товарів")
    print("2. Додати товар у кошик")
    print("3. Видалити товар з кошика")
    print("4. Купити товари з кошика")
    print("5. Увійти як адміністратор (залишки)")
    print("0. Вихід")

    choice = input("Оберіть дію: ")

    if choice == "1":
        show_catalog()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        remove_from_cart()
    elif choice == "4":
        buy_cart()
    elif choice == "5":
        admin_panel()
    elif choice == "0":
        print("До побачення!")
        break
    else:
        print("Невірний вибір!")
