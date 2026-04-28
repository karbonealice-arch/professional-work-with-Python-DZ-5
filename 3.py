from datetime import datetime
from application.salary import calculate_salary as cs
from application.db.people import get_employees as ge
import requests

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            call_time = datetime.now().strftime('%d.%m.%Y %H:%M:%S')
            func_name = old_function.__name__
            args_str = ', '.join([repr(arg) for arg in args])
            kwargs_str = ', '.join([f"{k}={repr(v)}" for k, v in kwargs.items()])
            all_args = ', '.join(filter(None, [args_str, kwargs_str]))
            result = old_function(*args, **kwargs)
            with open(path, 'a', encoding='utf-8') as log_file:
                log_entry = f'{call_time} - {func_name}({all_args}) -> {result}\n'
                log_file.write(log_entry)
            return result
        return new_function
    return __logger

path = '333.log'
calculate_salary = logger(path)(cs)
get_employees = logger(path)(ge)

@logger(path)
def get_netology():
    try:
        response = requests.get('https://netology.ru')
        print(f"Статус ответа от netology: {response.status_code}")
        return response.status_code
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при запросе к netology: {e}")
        return str(e)


if __name__ == '__main__':
    now = datetime.now()
    print(f"Текущая дата: {now.strftime('%d.%m.%Y %H:%M:%S')}")

    calculate_salary()
    get_employees()
    get_netology()
