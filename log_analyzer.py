import sys

counts = {"DEBUG":0,
          "INFO":0,
          "WARNING":0,
          "ERROR":0,
          "CRITICAL":0}
error_logs = []
invalid = 0

try:
    with open("scheduler.log","r",encoding="utf-8") as f:
        lines = f.readlines()
        print(len(lines))
except FileNotFoundError:
    print("no such file!")
    sys.exit(1)

print("=======日志统计=======")
for i in lines:
    t = i.split("] [")
    if len(t) < 4:
        invalid += 1
        continue
    if t[1] in counts:
        counts[t[1]]+=1
    if t[1] == "ERROR" or t[1] == "CRITICAL":
        error_logs.append(i)

for level,count in counts.items():
    print(level,count)
for r in error_logs:
    print(r)
print(invalid)