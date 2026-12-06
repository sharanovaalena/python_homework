from address import Address
from mailing import Mailing

to_addr = Address("160000", "Вологда", "Мира", "10", "25")
from_addr = Address("101000", "Москва", "Тверская", "5", "12")

mailing = Mailing(to_addr, from_addr, 450, "RU123456789")

print(
    f"Отправление {mailing.track} из {mailing.from_address.index}, "
    f"{mailing.from_address.city}, {mailing.from_address.street}, "
    f"{mailing.from_address.house} - {mailing.from_address.apartment} "
    f"в {mailing.to_address.index}, {mailing.to_address.city}, "
    f"{mailing.to_address.street}, {mailing.to_address.house} -"
    f"{mailing.to_address.apartment}. Стоимость {mailing.cost} рублей."
)
