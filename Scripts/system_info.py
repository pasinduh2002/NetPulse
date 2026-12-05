import platform
import psutil


print("System:", platform.system())
print("Processor:", platform.processor())

print(
    "CPU Usage:",
    psutil.cpu_percent(),
    "%"
)

print(
    "Memory Usage:",
    psutil.virtual_memory().percent,
    "%"
)
