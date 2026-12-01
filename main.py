import matplotlib.pyplot as plt
import numpy as np
from graph import graph
from extractor import Extractor
import csv

def main():
    print("Enter file name: ")
    file = input()
    def confirm (prompt):
        while True:
            answer = input(prompt).strip().lower()
            if answer not in ("y", "yes"):
                print ("Try again:")
                return False
            else:
                return True

    with open(file, 'r') as csvfile:
        reader = csv.reader(csvfile)
        docRows = list(csv.reader(csvfile))
        while True:
            print("Enter your body weight column name")
            bodyWeight = input()
            weightData = Extractor(bodyWeight,docRows).extract()

            if confirm("Is this correct? "):
                break
        while True:
            print("Enter your data 1 column name. Press enter to skip.")
            steps = input()
            stepsData = Extractor(steps,docRows).extract()

            if confirm("Is this correct? "):
                break
        while True:
            print("Enter your data 2 column name, Press enter to skip")
            perf = input()
            perfData = Extractor(perf,docRows).extract()

            if confirm("Is this correct? "):
                break

        graph(stepsData,weightData,perfData)

main()
