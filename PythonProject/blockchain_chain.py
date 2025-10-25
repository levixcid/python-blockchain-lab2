from blockchain import Block  # Імпорт класу Block з попереднього файлу
from transaction import Transaction  # Імпорт класу Транзакція

class Blockchain:
    def __init__(self):
        # Основний ланцюг блоків
        self.chain = [self.create_genesis_block()]
        # Тимчасовий пул транзакцій
        self.pending_transactions = []

    def create_genesis_block(self):
        """
        Створює перший (початковий) блок у ланцюгу.
        """
        return Block(0, "Початковий блок (генезис)", "0")

    def get_last_block(self):
        """
        Повертає останній блок у ланцюгу.
        """
        return self.chain[-1]

    # 🆕 Додаємо транзакцію у пул
    def add_transaction(self, sender, receiver, amount):
        """
        Додає транзакцію у тимчасовий пул перед майнінгом.
        """
        new_transaction = Transaction(sender, receiver, amount)
        self.pending_transactions.append(new_transaction)
        print(f"✅ Додано транзакцію: {new_transaction}")

    # 🧱 "Майнінг" нового блоку
    def mine_block(self):
        """
        Створює новий блок із поточних транзакцій у пулі.
        """
        if not self.pending_transactions:
            print("⚠️ Немає транзакцій для майнінгу.")
            return

        previous_block = self.get_last_block()
        new_index = previous_block.index + 1

        # Формуємо дані блоку у вигляді списку рядків (транзакції)
        block_data = [repr(tx) for tx in self.pending_transactions]

        new_block = Block(new_index, block_data, previous_block.hash)
        self.chain.append(new_block)

        print(f"⛏️ Блок №{new_block.index} успішно здобуто (майнінг завершено).")
        print(f"📦 Містить {len(block_data)} транзакцій.")

        # Очищаємо пул
        self.pending_transactions = []

    def add_block(self, data):
        """
        Старий метод — додає блок напряму (для тестів).
        """
        previous_block = self.get_last_block()
        new_index = previous_block.index + 1
        new_block = Block(new_index, data, previous_block.hash)
        self.chain.append(new_block)

    def show_chain(self):
        """
        Виводить інформацію про всі блоки у ланцюгу в зручному форматі.
        """
        print("\n==================== БЛОКЧЕЙН ====================\n")
        for block in self.chain:
            print(f"🔹 Блок №{block.index}")
            print(f"📅 Дата створення: {block.timestamp}")
            print(f"📦 Дані: {block.data}")
            print(f"🔗 Хеш попереднього блоку: {block.previous_hash}")
            print(f"🧩 Хеш цього блоку: {block.hash}")
            print("-" * 60)
        print("\n=================================================\n")

    def is_chain_valid(self):
        """
        Перевіряє цілісність ланцюга блоків.
        Повертає True, якщо всі блоки мають коректні хеші.
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            if current_block.hash != current_block.calculate_hash():
                print(f"❌ Помилка: Хеш блоку №{current_block.index} змінено!")
                return False

            if current_block.previous_hash != previous_block.hash:
                print(f"❌ Помилка: порушено зв’язок між блоками №{previous_block.index} і №{current_block.index}!")
                return False

        print("✅ Ланцюг цілісний. Усі хеші співпадають.")
        return True


# --- Приклад використання ---
if __name__ == "__main__":
    blockchain = Blockchain()

    # 🔹 Додаємо кілька транзакцій у пул
    blockchain.add_transaction("Nazar", "Lena", 150)
    blockchain.add_transaction("Lena", "Miku", 75)
    blockchain.add_transaction("Miku", "Anton", 200)

    # ⛏️ Майнінг нового блоку
    blockchain.mine_block()

    # 🔹 Додаємо ще кілька транзакцій
    blockchain.add_transaction("Nazar", "Ghostik", 500)
    blockchain.add_transaction("Lena", "Sasha", 300)

    # ⛏️ Майнінг другого блоку
    blockchain.mine_block()

    # 🧩 Виводимо повний блокчейн
    blockchain.show_chain()

    # ✅ Перевіряємо цілісність
    blockchain.is_chain_valid()
