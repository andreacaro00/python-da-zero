from datetime import datetime

adesso = datetime.now().strftime("%d/%m/%y %H:%M")
print(adesso)
days = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
today = days[datetime.now().weekday()]
print(today)

def get_time():
    days = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
    now = datetime.now().strftime("%d/%m/%y %H:%M")
    today = days[datetime.now().weekday()]
    return f"{today} {now}"

print(get_time())