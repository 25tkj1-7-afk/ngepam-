{
  "jadwal": [
    {"hari": "Senin", "jam": "10:00", "kegiatan": "Ngepam Pagi"},
    {"hari": "Rabu", "jam": "14:00", "kegiatan": "Ngepam Siang"},
    {"hari": "Jumat", "jam": "20:00", "kegiatan": "Ngepam Malam"}
  ]
}
import json
from datetime import datetime

def load_schedule():
    with open("schedule.json", "r") as file:
        return json.load(file)["jadwal"]

def display_schedule():
    jadwal = load_schedule()
    print("=== JADWAL NGEPAM ===")
    for item in jadwal:
        print(f"{item['hari']} | {item['jam']} | {item['kegiatan']}")

if __name__ == "__main__":
    display_schedule()
import json

def export_for_obs():
    with open("schedule.json", "r") as file:
        jadwal = json.load(file)["jadwal"]

    with open("schedule_obs.txt", "w") as out:
        out.write("=== JADWAL NGEPAM ===\n")
        for j in jadwal:
            out.write(f"{j['hari']} - {j['jam']} - {j['kegiatan']}\n")

if __name__ == "__main__":
    export_for_obs()
git init
git add .
git commit -m "jadwal ngepam v1"
git branch -M main
git remote add origin https://github.com/USERNAME/NAMA-REPO.git
git push -u origin main
python3 export_to_obs.py
