import time

import json
import requests

class HWMonitor:
    def __init__(self, link, json_overwrite = ""):
        self.link = link
        self.json_overwrite = json_overwrite

    def update(self):
        if (self.json_overwrite!=""):
            with open(self.json_overwrite, "r", encoding="utf-8") as f:
                self.hw_json = json.load(f)
                return
        try:
            self.hw_json = requests.get("http://localhost:8085/data.json").json()
            time.sleep(2)
        except ConnectionRefusedError:
            print(f"You need to launch Open Hardware Monitor with remote server enabled first")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def __get_cpu_data(self):
        data = self.hw_json
        data = data["Children"][0]["Children"][1]
        name = str(data["Text"])
        data = data["Children"]

        temp = int(str(data[1]["Children"][0]["Value"]).split(",")[0])

        clock = 0
        n = 0

        for i in data[0]["Children"]:
            if ("Core" in i.get("Text", 0)):
                n += 1
                clock += int(str(i["Value"]).split(",")[0])
        clock = int(clock / n)

        load = int(str(data[2]["Children"][0]["Value"]).split(",")[0])
        return (self.__shorten_name(name), temp, clock, load)  # str int int int

    def __get_ram_data(self):
        data = self.hw_json
        data = data["Children"][0]["Children"][2]["Children"][1]["Children"]
        used = float(data[0]["Value"].split(" ")[0].replace(",", "."))
        available = float(data[1]["Value"].split(" ")[0].replace(",", "."))
        return (used, available)  # float float

    def __get_gpu_data(self):
        data = self.hw_json
        data = data["Children"][0]["Children"][3]
        name = str(data["Text"])
        data = data["Children"]
        temp = int(str(data[1]["Children"][0]["Value"]).split(",")[0])
        core_load = int(str(data[2]["Children"][0]["Value"]).split(",")[0])
        mem_load = int(str(data[2]["Children"][4]["Value"]).split(",")[0])
        return (self.__shorten_name(name), temp, core_load, mem_load)  # str int int int

    def __shorten_name(self, name):
        name = name.split(" ")
        name = [i for i in name if any(ch.isdigit() for ch in i)]
        name.sort(key=len, reverse=True)
        return name[0]


    def get_data(self):
        self.update()
        return self.__get_cpu_data()+self.__get_gpu_data()+self.__get_ram_data()