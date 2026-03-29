import requests


def save_page_to_file(url: str, filename: str) -> None:
    """
    Загружает контент страницы по URL и сохраняет его в текстовый файл.
    Включает обработку ошибок сети и доступа.
    """
    try:
        response = requests.get(url, timeout=10)

        response.raise_for_status()

        with open(filename, "w", encoding="utf-8") as f:
            f.write(response.text)

        print(f"--- Успех! Страница {url} сохранена в файл '{filename}' ---")

    except requests.exceptions.HTTPError as http_err:
        print(f"Ошибка HTTP: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Ошибка соединения: проверьте интернет или правильность URL.")
    except requests.exceptions.Timeout:
        print("Ошибка: Время ожидания ответа истекло.")
    except Exception as err:
        print(f"Произошла непредвиденная ошибка: {err}")


def main() -> None:
    """Пример использования скрипта для загрузки данных"""
    target_url: str = "https://www.google.com"
    output_file: str = "downloaded_page.txt"

    print(f"Начинаем загрузку страницы: {target_url}...")
    save_page_to_file(target_url, output_file)


if __name__ == "__main__":
    main()
