import datetime

class Transaction:
    def __init__(self, sender, receiver, amount):
        """
        Клас описує одну транзакцію в системі.
        :param sender: Відправник (ім’я або ідентифікатор)
        :param receiver: Одержувач
        :param amount: Сума транзакції
        """
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = datetime.datetime.now()  # час створення транзакції

    def __repr__(self):
        """
        Текстове представлення транзакції для зручного відображення.
        """
        return f"[{self.timestamp}] {self.sender} → {self.receiver}: {self.amount} монет"
