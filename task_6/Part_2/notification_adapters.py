import random
from typing import List


class MessageSender:
    """Базовый интерфейс для отправки сообщений"""

    def send_message(self, message: str) -> None:
        pass


class SMSService:
    def send_sms(self, phone_number: str, message: str) -> None:
        if random.choice([True, False]):
            raise ConnectionError("Сеть оператора недоступна.")
        print(f"[SMS API] Отправка на {phone_number}: {message}")


class EmailService:
    def send_email(self, email_address: str, message: str) -> None:
        print(f"[Email API] Отправка на {email_address}: {message}")


class PushService:
    def send_push(self, device_id: str, message: str) -> None:
        print(f"[Push API] Отправка на устройство {device_id}: {message}")


class SMSAdapter(MessageSender):
    def __init__(self, sms_service: SMSService, phone_number: str):
        self.sms_service = sms_service
        self.phone_number = phone_number

    def send_message(self, message: str) -> None:
        try:
            self.sms_service.send_sms(self.phone_number, message)
        except Exception as e:
            print(f" Ошибка отправки SMS на {self.phone_number}: {e}")


class EmailAdapter(MessageSender):
    def __init__(self, email_service: EmailService, email_address: str):
        self.email_service = email_service
        self.email_address = email_address

    def send_message(self, message: str) -> None:
        try:
            self.email_service.send_email(self.email_address, message)
        except Exception as e:
            print(f"Ошибка отправки Email на {self.email_address}: {e}")


class PushAdapter(MessageSender):
    def __init__(self, push_service: PushService, device_id: str):
        self.push_service = push_service
        self.device_id = device_id

    def send_message(self, message: str) -> None:
        try:
            self.push_service.send_push(self.device_id, message)
        except Exception as e:
            print(f"Ошибка отправки Push на {self.device_id}: {e}")


class NotificationSystem:
    """Управляет списком адаптеров и делает массовую рассылку"""

    def __init__(self, senders: List[MessageSender]):
        self.senders = senders

    def notify_all(self, message: str) -> None:
        print(f"\n--- Запуск массовой рассылки: '{message}' ---")
        for sender in self.senders:
            sender.send_message(message)
        print("--- Рассылка завершена ---\n")


def main() -> None:
    sms_api = SMSService()
    email_api = EmailService()
    push_api = PushService()

    adapters: List[MessageSender] = [
        SMSAdapter(sms_api, "+380123456789"),
        EmailAdapter(email_api, "user@example.com"),
        PushAdapter(push_api, "device_x123")
    ]

    notifier = NotificationSystem(adapters)

    notifier.notify_all("Внимание! Технические работы на сервере начнутся через 15 минут.")


if __name__ == "__main__":
    main()
