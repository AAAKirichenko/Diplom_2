import faker

fake = faker.Faker()

def generate_user_data():
    name = fake.first_name()
    password = fake.password()
    email = fake.email()
    return {"email": email, "password": password, "name": name}

