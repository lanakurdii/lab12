# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 13:56:18 2026

@author: dell
"""

def points_by_team(scores, teams):
    totals = {}
    for team_name, members in teams.items():
        total = 0
        for player in members:
            total += scores[player]
        totals[team_name] = total
    return totals


def main():
    scores = {}
    teams = {}

    with open("players.txt", "r") as file:
        for line in file:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split()
            name = parts[0]
            points = int(parts[1])
            team = parts[2]

            scores[name] = points
            if team not in teams:
                teams[team] = []
            teams[team].append(name)

    print("Scores:", scores)
    print("Teams:", teams)
    totals = points_by_team(scores, teams)
    print("Points by team:", totals)


if __name__ == "__main__":
    main()