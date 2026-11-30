
import json
from pathlib import Path


# Find the project's data folder
DATA_FOLDER = Path(__file__).resolve().parent.parent / "data"

# Location of the business information
BUSINESS_FILE = DATA_FOLDER / "business.json"


def save_business(business):
    DATA_FOLDER.mkdir(exist_ok=True)

    business_data = {
        "business_name": business.business_name,
        "owner_name": business.owner_name,
        "category": business.category,
        "location": business.location,
        "is_registered": business.is_registered,
    }

    with open(BUSINESS_FILE, "w") as file:
        json.dump(business_data, file, indent=4)


def load_business():
    if not BUSINESS_FILE.exists():
        return None

    with open(BUSINESS_FILE, "r") as file:
        return json.load(file)

# Location of the transaction information
TRANSACTIONS_FILE = DATA_FOLDER / "transactions.json"


def save_transaction(transaction):
    DATA_FOLDER.mkdir(exist_ok=True)

    transactions = load_transactions()

    transaction_data = {
        "transaction_id": transaction.transaction_id,
        "description": transaction.description,
        "transaction_type": transaction.transaction_type,
        "amount": transaction.amount,
        "category": transaction.category,
        "date": transaction.date,
    }

    transactions.append(transaction_data)

    with open(TRANSACTIONS_FILE, "w") as file:
        json.dump(transactions, file, indent=4)


def load_transactions():
    if not TRANSACTIONS_FILE.exists():
        return []

    with open(TRANSACTIONS_FILE, "r") as file:
        return json.load(file)



# ---------------------------------
# BUSINESS READINESS STORAGE
# ---------------------------------

READINESS_FILE = DATA_FOLDER / "readiness.json"


def save_readiness(answers):

    DATA_FOLDER.mkdir(exist_ok=True)

    with open(READINESS_FILE, "w") as file:
        json.dump(answers, file, indent=4)


def load_readiness():

    if not READINESS_FILE.exists():
        return {}

    with open(READINESS_FILE, "r") as file:
        return json.load(file)
