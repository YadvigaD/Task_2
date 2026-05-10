from faker import Faker

def user():
    faker = Faker()
    return {
        "email": faker.email(),
        "password": faker.password(),
        "name": faker.name()
    }

