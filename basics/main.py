from datetime import datetime
current_time = datetime.now().strftime("%H:%M:%S")
with open("/mnt/d/Python/basics/time.txt", "w") as file:
    file.write(current_time)


