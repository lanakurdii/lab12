# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 13:55:17 2026

@author: dell
"""

def main():
    records = []

    try:
        with open("scores.txt", "r") as file:
            for line in file:
                cleaned = line.strip()
                if not cleaned:
                    continue
                parts = cleaned.split(",")
                if len(parts) != 2:
                    continue
                name = parts[0].strip()
                score_str = parts[1].strip()
                try:
                    score = int(score_str)
                except ValueError:
                    continue
                records.append([name, score])
    except FileNotFoundError:
        print("File not found.")
        return

    for record in records:
        if record[0] == "Karim":
            print(record[1])

    print(len(records))

    updated_records = []
    for record in records:
        name = record[0]
        score = record[1]
        if name == "Nour":
            continue
        if name == "Maya":
            score = 88
        updated_records.append([name, score])

    with open("scores.txt", "w") as file:
        for record in updated_records:
            file.write(f"{record[0]}, {record[1]}\n")

    with open("pass.txt", "w") as pass_file:
        for record in updated_records:
            if record[1] >= 60:
                pass_file.write(f"{record[0]}\n")


if __name__ == "__main__":
    main()