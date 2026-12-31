import sys
import re

counts = {"DEBUG":0,
          "INFO":0,
          "WARNING":0,
          "ERROR":0,
          "CRITICAL":0}
error_logs = []
invalid = 0

try:
    with open("network.log","r",encoding="utf-8") as f:
        lines = f.readlines()
        print(len(lines))
except FileNotFoundError:
    print("no such file!")
    sys.exit(1)

ui = r"\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] \[(DEBUG|INFO|WARNING|ERROR|CRITICAL)\] \[([^]]+)\] \[([^]]*)\]"

print("=======日志统计=======")
for i in lines:
    gu = re.fullmatch(ui,i.rstrip("\r\n"))
    if gu is None:
        invalid += 1
        continue
    level = gu.group(2)
    counts[level] += 1
    if level in ("ERROR","CRITICAL"):
        error_logs.append(i)

for level,count in counts.items():
    print(level,count)
for r in error_logs:
    print(r)
print(invalid)

total_checks = counts["INFO"] + counts["WARNING"]
if total_checks > 0:
    rate = counts["INFO"] / total_checks * 100
    print(f"网络应答率:{rate:.2f}%")
else:
    print("暂无监测数据")
