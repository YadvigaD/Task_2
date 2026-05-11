from faker import Faker
import time

def user():
    faker = Faker()
    timestamp = int(time.time() * 1000) % 1000000
    return {
        "email": f"{faker.user_name()}_{timestamp}@example.com",
        "password": faker.password(length=12),
        "name": faker.name()
    }

