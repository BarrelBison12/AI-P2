import os

files = ["AISearchfile026.txt", "AISearchfile042.txt", "AISearchfile048.txt", "AISearchfile058.txt", "AISearchfile175.txt", "AISearchfile180.txt", "AISearchfile535.txt"]

for file in files:
    for i in range(0, 51):
        os.system("python AlgBenhanced.py " + file)