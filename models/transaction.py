
from datetime import datetime
from uuid import uuid4


class Transaction:
    def __init__(
        self,
        description,
        transaction_type,
        amount,
        category
    ):
        self.transaction_id = str(uuid4())
        self.description = description
        self.transaction_type = transaction_type
        self.amount = float(amount)
        self.category = category
        self.date = datetime.now().strftime("%Y-%m-%d")
