import requests

URL = "http://localhost:8085/data.json"

def get_sensors():
    """Получаем JSON от OHM/LHM"""
    try:
        return requests.get(URL).json()
    except Exception as e:
        print("Ошибка подключения:", e)
        return None


def find_sensors(data, sens_type=None, contains=None):
    """
    Универсальный поиск сенсоров.
    sens_type — тип сенсора (Temperature, Clock, Load)
    contains — подстрока в названии сенсора (например 'CPU')
    """
    result = []

    def walk(node):
        if "Children" in node:
            for child in node["Children"]:
                walk(child)

        for s in node.get("Sensors", []):
            ok = True
            if sens_type and s.get("SensorType") != sens_type:
                ok = False
            if contains and contains.lower() not in s.get("Name", "").lower():
                ok = False
            if ok:
                result.append(s)

    walk(data)
    return result


data = get_sensors()
if not data:
    exit()

# -------- CPU SENSORS --------
cpu_temps = find_sensors(data, sens_type="Temperature", contains="CPU")
cpu_clocks = find_sensors(data, sens_type="Clock", contains="CPU")
cpu_loads = find_sensors(data, sens_type="Load", contains="CPU")

print("=== Температуры CPU ===")
for s in cpu_temps:
    print(s["Name"], "=", s["Value"], s["Unit"])

print("\n=== Частоты CPU ===")
for s in cpu_clocks:
    print(s["Name"], "=", s["Value"], s["Unit"])

print("\n=== Нагрузка CPU ===")
for s in cpu_loads:
    print(s["Name"], "=", s["Value"], s["Unit"])
