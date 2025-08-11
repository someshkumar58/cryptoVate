import random
import datetime

def fetch_user_data(wallet_address):
    """
    Fake blockchain data fetcher (for demo).
    Replace with Web3.py or API call in real system.
    """
    return {
        "wallet": wallet_address,
        "transaction_count": random.randint(5, 500),
        "total_value": random.uniform(100, 50000),  # in USD
        "account_age_years": random.randint(1, 10),
        "is_staking": random.choice([True, False])
    }
