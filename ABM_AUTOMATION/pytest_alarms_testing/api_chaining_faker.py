from faker import Faker

class TestFakeDataGeneration:
    def test_fake_data_generation(self):
        faker = Faker()
        full_name = faker.name()
        first_name = faker.first_name()
        lastname = faker.last_name()
        email = faker.email()
        password = faker.password()
        phonenon = faker.phone_number()
        
        print('full name:', full_name)
        print(first_name)
        print(lastname)
        print(email)
        print(password)
        print(phonenon)
        
        
        