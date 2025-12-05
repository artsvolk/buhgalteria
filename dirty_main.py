from datetime import datetime
from application.salary import *
from application.db.people import *


if __name__ == '__main__':
    print(f"Текущая дата (из dirty_main): {datetime.now().strftime('%Y-%m-%d')}")
    calculate_salary()
    get_employees()