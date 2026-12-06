# Week 4 - Project 3
# Reusable data functions

import json


def load_json(filename):
    with open(filename, "r") as file:
        return json.load(file)
