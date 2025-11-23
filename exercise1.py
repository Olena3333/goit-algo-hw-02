from queue import Queue
import time
import random

# Черга заявок
queue = Queue()

# Лічильник заявок (для унікальних ID)
request_id = 1

def generate_request():
    """Створює та додає нову заявку до черги."""
    global request_id
    request = f"Request-{request_id}"
    queue.put(request)
    print(f"Створено заявку: {request}")
    request_id += 1


def process_request():
    """Обробляє одну заявку з черги."""
    if not queue.empty():
        request = queue.get()
        print(f"Обробляємо заявку: {request}")
        time.sleep(0.5)  # Імітація часу обробки
    else:
        print("Черга порожня. Немає заявок для обробки.")


def main():
    print("Система обробки заявок запущена.")
    print("Натисніть CTRL+C, щоб зупинити виконання.\n")

    try:
        while True:
            # Імітація випадкової появи нової заявки
            if random.random() < 0.6:  # 60% шанс створення нової заявки
                generate_request()

            # Обробка заявок
            process_request()

            # Невелика затримка для зручності спостереження
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nРоботу завершено користувачем.")


if __name__ == "__main__":
    main()

