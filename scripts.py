import os
import shutil
import re
import requests

# ---------------------------------------------------------
# 1) MOVE ALL .JPG FILES
# ---------------------------------------------------------

source_folder = r"D:\source"
destination_folder = r"D:\dest"

# Create destination folder if missing
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

moved_files = []

for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        src = os.path.join(source_folder, file)
        dst = os.path.join(destination_folder, file)
        shutil.move(src, dst)
        moved_files.append(file)

# ---------------------------------------------------------
# 2) EXTRACT EMAIL ADDRESSES (using your provided email)
# ---------------------------------------------------------

content = "Please contact me at nitinntambat@gmail.com for details."

output_emails = "emails_extracted.txt"

# STRICT + PROPER EMAIL REGEX (most accurate general pattern)
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

emails = re.findall(email_pattern, content)

with open(output_emails, "w") as f:
    for mail in emails:
        f.write(mail + "\n")

# ---------------------------------------------------------
# 3) SCRAPE THE TITLE OF A REAL WEBPAGE
# ---------------------------------------------------------

url = "https://www.python.org"       # REAL working website
response = requests.get(url)
html = response.text

title_match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
title = title_match.group(1).strip() if title_match else "No title found"

with open("webpage_title.txt", "w") as f:
    f.write("Scraped Webpage Title:\n")
    f.write(title)

# ---------------------------------------------------------
# 4) SUMMARY OUTPUT
# ---------------------------------------------------------

with open("summary.txt", "w") as f:
    f.write("TASK AUTOMATION SUMMARY\n")
    f.write("------------------------\n\n")
    
    f.write("1) Moved .jpg Files:\n")
    if moved_files:
        for file in moved_files:
            f.write("- " + file + "\n")
    else:
        f.write("No JPG files found.\n")
    
    f.write("\n2) Emails Extracted:\n")
    if emails:
        for mail in emails:
            f.write("- " + mail + "\n")
    else:
        f.write("No emails found.\n")
    
    f.write("\n3) Webpage Title Scraped:\n")
    f.write(title + "\n")

print("Automation Task Completed Successfully!")
