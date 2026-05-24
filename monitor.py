import psutil          # reads CPU, memory, disk info
import os              # reads environment variables
import datetime        # gets current time

# get current timestamp
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# read an optional config from environment variable
# if not set, default to 80
ALERT_THRESHOLD = int(os.environ.get("ALERT_THRESHOLD", 80))

print(f"=== System Monitor Run: {now} ===")

# --- CPU ---
cpu = psutil.cpu_percent(interval=1)   # measure over 1 second
print(f"CPU usage    : {cpu}%")
if cpu > ALERT_THRESHOLD:
    print(f"  WARNING: CPU is above {ALERT_THRESHOLD}%!")

# --- Memory ---
mem = psutil.virtual_memory()
mem_percent = mem.percent
mem_used = round(mem.used / (1024**3), 2)    # convert bytes to GB
mem_total = round(mem.total / (1024**3), 2)
print(f"Memory usage : {mem_percent}% ({mem_used}GB / {mem_total}GB)")
if mem_percent > ALERT_THRESHOLD:
    print(f"  WARNING: Memory is above {ALERT_THRESHOLD}%!")

# --- Disk ---
disk = psutil.disk_usage("/")
disk_percent = disk.percent
disk_used = round(disk.used / (1024**3), 2)
disk_total = round(disk.total / (1024**3), 2)
print(f"Disk usage   : {disk_percent}% ({disk_used}GB / {disk_total}GB)")
if disk_percent > ALERT_THRESHOLD:
    print(f"  WARNING: Disk is above {ALERT_THRESHOLD}%!")

print("=== Done ===")
