"""Модуль для работы с файлом vacations_dataset.csv"""
import csv
import statistics as st
import itertools as it
from datetime import date


# Функции
def load_vacations(filename):
    """Загрузка датасета vacations_dataset.csv\n
    filename - путь и имя файла
    """

    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        lst = []
        for row in reader:
            row["start date"] = date.strptime(row["start date"], "%m/%d/%Y")
            row["end date"] = date.strptime(row["end date"], "%m/%d/%Y")
            lst.append(row)

    return lst


def get_vacation_duration(vacation):
    """Количество дней отпуска для одной записи\n
    vacation - одна строка из датасета
    """

    return (vacation["end date"] - vacation["start date"]).days + 1


def get_list_by_vacation(data, vacation_status):  # Вспомогательная функция
    """Список сотрудников по введенному статусу отпуска\n
    data - список сотрудников\n
    vacation_status - статус отпуска
    """

    return [el for el in data if el["vacation_status"] == vacation_status]


def total_taken_days(data):
    """Общее количество дней отпуска, которые были взяты\n
    data - список сотрудников
    """

    lst = get_list_by_vacation(data, "taken")
    return sum(get_vacation_duration(el) for el in lst)


def average_vacation_duration(data):
    """Средняя длительность отпуска\n
    data - список сотрудников
    """

    return st.fmean(get_vacation_duration(el) for el in data)


def median_vacation_duration(data):
    """Медианная длительность отпуска\n
    data - список сотрудников
    """

    return st.median(get_vacation_duration(el) for el in data)


def group_by_field(data, group_field):  # Вспомогательная функция
    """Группировка по заданному полю с подсчетом дней отпуска\n
    data - список сотрудников\n
    group_field - поле для группировки\n
    Возвращает список данных с {group_field}, all_days
    """

    lst = [{group_field: el[group_field],
            "days": get_vacation_duration(el)} for el in data]
    lst.sort(key=lambda x: x[group_field])
    new_lst = []

    for key, group in it.groupby(lst, lambda x: x[group_field]):
        all_days = sum(days["days"] for days in group)
        new_lst.append({group_field: key, "all_days": all_days})

    return new_lst


def top_employee_by_taken_days(data):
    """Сотрудники, которые взяли наибольшее число дней отпуска\n
    data - список сотрудников\n
    Возвращает список строк в виде:\n
    '{name} -> {количество дней отпуска} days'
    """

    new_lst = get_list_by_vacation(data, "taken")
    new_lst = group_by_field(new_lst, "name")

    max_cnt_days = max(el["all_days"] for el in new_lst)

    return [el["name"] + " -> " + str(el["all_days"]) + " days"
            for el in new_lst if el["all_days"] == max_cnt_days]


def department_with_most_taken_days(data):
    """Департаменты с наибольшим числом дней отпуска\n
    data - список сотрудников\n
    Возвращает список строк в виде:\n
    '{department} -> {количество дней отпуска} days'
    """

    new_lst = get_list_by_vacation(data, "taken")
    new_lst = group_by_field(new_lst, "department")

    max_cnt_days = max(el["all_days"] for el in new_lst)

    return [el["department"] + " -> " + str(el["all_days"]) + " days"
            for el in new_lst if el["all_days"] == max_cnt_days]


def total_planned_days(data):
    """Общее количество запланированных дней отпуска\n
    data - список сотрудников
    """

    lst = get_list_by_vacation(data, "planned")
    return sum(get_vacation_duration(el) for el in lst)


def nearest_planned_vacation(data):
    """Ближайшие запланированные отпуска\n
    data - список сотрудников\n
    Возвращает список данных с Employee, Start date, End date, Duration
    """

    lst = [el for el in get_list_by_vacation(data, "planned")
           if el["start date"] > date.today()]
    min_start = min(el["start date"] for el in lst)
    lst = [{"Employee": el["name"],
            "Start date": date.strftime(el["start date"], "%Y-%m-%d"),
            "End date": date.strftime(el["end date"], "%Y-%m-%d"),
            "Duration": str(get_vacation_duration(el)) + " days"}
           for el in lst if el["start date"] == min_start]
    lst.sort(key=lambda x: x["Employee"])

    return lst


def longest_vacation(data):
    """Сотрудники с самым длинным отпуском\n
    data - список сотрудников\n
    Возвращает список данных с Employee, Duration, Start date
    """

    lst = get_list_by_vacation(data, "taken")
    max_days = max(get_vacation_duration(el) for el in lst)
    lst = [{"Employee": el["name"],
            "Duration": str(get_vacation_duration(el)) + " days",
            "Start date": date.strftime(el["start date"], "%Y-%m-%d")}
           for el in lst if get_vacation_duration(el) == max_days]

    return lst


def get_emp_days(data, column, old_column=None):  # Вспомогательная функция
    """Формирование количества дней отпуска для каждой строки по годам\n
       data - список сотрудников\n
       column - первая колонка файла\n
       old_column=None - колонка в файле-источнике.
       None - название колонки файла совпадает с колонкой файла-источника\n
       Возвращает список данных с {column}, {годом}, vacation_status
    """

    if old_column is None:
        old_column = column
    new_lst = []

    for el in data:
        if el["start date"].year == el["end date"].year:
            new_lst.append({column: el[old_column],
                            el["start date"].year: get_vacation_duration(el),
                            "vacation_status": el["vacation_status"]})
        else:  # при переходе отпуска на другой год формируются 2 строки
            # Часть до конца года
            date_end = "31/12/" + str(el["start date"].year)
            date_end = date.strptime(date_end, "%d/%m/%Y")

            date_count = (date_end - el["start date"]).days + 1
            new_lst.append({column: el[old_column],
                            el["start date"].year: date_count,
                            "vacation_status": el["vacation_status"]})

            # Часть с нового года
            date_start = "01/01/" + str(el["end date"].year)
            date_start = date.strptime(date_start, "%d/%m/%Y")
            date_count = (el["end date"] - date_start).days + 1
            new_lst.append({column: el[old_column],
                            el["end date"].year: date_count,
                            "vacation_status": el["vacation_status"]})

    return new_lst


def csv_header(data, column):  # Вспомогательная функция
    """Заголовок для файла с введенной первой колонкой\n
    data - список сотрудников\n
    column - первая колонка файла
    """

    lst = [el["start date"].year for el in data]
    lst += [el["end date"].year for el in data]
    years = sorted(list(set(lst)))

    return [column] + years + ["total"]


def csv_rows(data, column, old_column=None):  # Вспомогательная функция
    """Формирование строк для файла с введенной первой колонкой\n
    data - список сотрудников\n
    column - первая колонка файла\n
    old_column=None - колонка в файле-источнике.
    None - название колонки файла совпадает с колонкой файла-источника\n
    Возвращает список данных с {column}, {годом}, total
    """

    if old_column is None:
        old_column = column

    new_lst = get_emp_days(data, column, old_column)
    new_lst.sort(key=lambda x: x[column])
    final_lst = []

    for emp, emp_group in it.groupby(new_lst, lambda x: x[column]):
        dict_emp = {column: emp}

        for gr in emp_group:
            for key, value in gr.items():
                if key not in [column, "vacation_status"]:
                    dict_emp[key] = dict_emp.get(key, 0) + value

        dict_emp["total"] = sum(value for key, value in dict_emp.items()
                                if key not in [column, "vacation_status"])
        final_lst.append(dict_emp)

    return final_lst


# Отчеты
def export_employee_yearly_statistics(data, output_file):
    """Отчет по суммарному количеству отгулянных дней отпуска сотрудников\n
    data - список сотрудников\n
    output_file - путь и имя файла, в который формировать отчет
    """

    lst = get_list_by_vacation(data, "taken")
    new_lst = csv_rows(lst, "employee", "name")

    with open(output_file, 'w+', newline='') as f:
        writer = csv.DictWriter(f, csv_header(data, "employee"), restval=0)
        writer.writeheader()
        writer.writerows(new_lst)


def export_department_yearly_statistics(data, output_file):
    """Отчет со статистикой по департаментам\n
    data - список сотрудников\n
    output_file - путь и имя файла, в который формировать отчет
    """

    lst = get_list_by_vacation(data, "taken")
    new_lst = csv_rows(lst, "department")

    with open(output_file, 'w+', newline='') as f:
        writer = csv.DictWriter(f, csv_header(data, "department"), restval=0)
        writer.writeheader()
        writer.writerows(new_lst)


def export_top_employees_report(data, output_file):
    """Формирование рейтинга сотрудников\n
    data - список сотрудников\n
    output_file - путь и имя файла, в который формировать отчет
    """

    new_lst = get_list_by_vacation(data, "taken")
    new_lst = group_by_field(new_lst, "name")
    final_lst = []
    all_days = 0
    i = 0
    for el in sorted(new_lst, key=lambda x: x["all_days"], reverse=True):
        if all_days != el["all_days"]:
            i += 1
        all_days = el["all_days"]

        final_lst.append({"rank": i,
                          "employee": el["name"],
                          "taken_days": el["all_days"]})

    with open(output_file, 'w+', newline='') as f:
        writer = csv.DictWriter(f, final_lst[0].keys(), restval=0)
        writer.writeheader()
        writer.writerows(final_lst)


def export_department_summary(data, output_file):
    """Формирование файла со сводной статистикой по департаменту\n
    data - список сотрудников\n
    output_file - путь и имя файла, в который формировать отчет
    """

    lst = sorted(data, key=lambda x: [x["department"], x["name"]])
    final_lst = []

    for dep, dep_group in it.groupby(lst, lambda x: x["department"]):
        d_dep = {"department": dep,
                 "employees": 0,
                 "taken_days": 0,
                 "planned_days": 0,
                 "cancelled_days": 0}
        emp_count = 0
        emp = "None"

        for gr in dep_group:
            if emp != gr["name"]:
                emp_count += 1
            emp = gr["name"]

            field = gr["vacation_status"] + "_days"
            d_dep[field] = d_dep.get(field) + get_vacation_duration(gr)

        d_dep["employees"] = emp_count
        final_lst.append(d_dep)

    with open(output_file, 'w+', newline='') as f:
        writer = csv.DictWriter(f, final_lst[0].keys(), restval=0)
        writer.writeheader()
        writer.writerows(final_lst)


def export_yearly_summary(data, output_file):
    """Годовой агрегированный отчет\n
    data - список сотрудников\n
    output_file - путь и имя файла, в который формировать отчет
    """

    lst = get_emp_days(data, "employee", "name")
    lst.sort(key=lambda x: list(x.keys())[1])
    final_lst = []

    for year, year_group in it.groupby(lst, lambda x: list(x.keys())[1]):
        d_year = {"year": year,
                  "taken_days": 0,
                  "planned_days": 0,
                  "cancelled_days": 0}

        for gr in year_group:
            field = gr["vacation_status"] + "_days"
            d_year[field] = d_year.get(field) + gr[year]

        final_lst.append(d_year)

    with open(output_file, 'w+', newline='') as f:
        writer = csv.DictWriter(f, final_lst[0].keys(), restval=0)
        writer.writeheader()
        writer.writerows(final_lst)
