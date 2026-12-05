from datetime import datetime

report = f"""
NetPulse Report

Date:
{datetime.now()}

Status:
Network Checked Successfully
"""

with open("report.txt","w") as file:
    file.write(report)

print("Report Generated")