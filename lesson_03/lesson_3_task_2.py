from smartphone import Smartphone
catalog = [
    Smartphone("iphone", "15proMax", "+7900-0000-000"),
    Smartphone("sumsung", "Galaxy S26", "+7921-0000-000"),
    Smartphone("sumsung", "Galaxy Z", "+7951-2568-000"),
    Smartphone("Realme", "C100x", "+7921-6666-123"),
    Smartphone("Redmi", "Note", "+7921-4561-789")
    ]
for smartphone in catalog:
    print(f"{Smartphone.brand} - {Smartphone.model}. {Smartphone.namber}.")
