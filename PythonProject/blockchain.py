import hashlib
import datetime

class Block:
    def __init__(self, index, data, previous_hash):
        """
        Клас описує окремий блок у ланцюгу.
        """
        # Номер блоку
        self.index = index

        # Дата створення блоку
        self.timestamp = datetime.datetime.now()

        # Дані (наприклад, список транзакцій або текст)
        self.data = data

        # Хеш попереднього блоку
        self.previous_hash = previous_hash

        # Лічильник спроб (nonce), що змінюється під час майнінгу
        self.nonce = 0

        # Поточний хеш блоку (спочатку обчислюється без майнінгу)
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """
        Метод для обчислення SHA-256 хешу поточного блоку.
        Хеш залежить від: номера, дати, даних, хешу попереднього блоку та nonce.
        """
        block_content = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_content.encode()).hexdigest()

    def mine_block(self, difficulty):
        """
        Метод реалізує алгоритм Proof-of-Work.
        Шукає хеш, який починається з певної кількості нулів.
        """
        print(f"🚀 Початок майнінгу блоку №{self.index}... (складність: {difficulty})")
        target = "0" * difficulty  # наприклад, "0000"
        # Підбираємо nonce, доки хеш не починається з потрібної кількості нулів
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f"✅ Блок №{self.index} успішно здобуто! Хеш: {self.hash}\n")


# --- Приклад використання ---
if __name__ == "__main__":
    # Створюємо перший блок (генезис-блок)
    genesis_block = Block(0, "Початковий блок", "0")
    genesis_block.mine_block(3)  # Майнимо з невеликою складністю

    # Створюємо другий блок
    second_block = Block(1, "Тестові дані", genesis_block.hash)
    second_block.mine_block(3)

    # Виводимо інформацію
    print(f"Блок №{genesis_block.index}")
    print(f"Дата: {genesis_block.timestamp}")
    print(f"Хеш: {genesis_block.hash}\n")

    print(f"Блок №{second_block.index}")
    print(f"Дата: {second_block.timestamp}")
    print(f"Хеш попереднього: {second_block.previous_hash}")
    print(f"Хеш: {second_block.hash}")
