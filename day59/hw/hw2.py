def configure_car(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} -> {value}")

configure_car(brand="BMW", model="M5", year=2025, color="Black")