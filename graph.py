from cProfile import label
from signal import Handlers

import matplotlib.pyplot as plt
import numpy as np


def moving_average(data, window=7):
    if len(data) < window:
        return np.asarray(data)
    return np.convolve(data, np.ones(window) / window, mode='valid')


def plot_weight(ax, weight, metric):
    ax.plot(range(len(weight)), weight, color='green', linewidth=3)
    ax.set_title("Body Weight")
    ax.set_ylabel(metric)
    ax.set_xlabel("Days")


def data1(ax, steps):
    print("Enter data 1 display name")
    column=input()
    avg = moving_average(steps)
    ax.plot(range(len(steps)), steps,  linestyle='--', linewidth=0.5, label='raw data', color='grey')
    ax.plot(range(len(avg)), avg, label='weekly avarage')
    ax.set_title(column)
    ax.set_ylabel(f"{column} total")
    ax.set_xlabel("Days")


def data2(ax, perf):
    print("Enter data 2 display name")
    column=input()
    avg = moving_average(perf)
    ax.plot(range(len(perf)), perf,  linestyle='--', linewidth=0.5, label='raw data', color='grey')
    ax.plot(range(len(avg)), avg, label='weekly avarage')
    ax.set_title(column)
    ax.set_ylabel(f"{column} total")
    ax.set_xlabel("Days")
    ax.legend()


def graph(steps, weight, perf):
    if len(weight) == 0:
        print("no weight found, this data must be imported.")
        return

    weightMetric = input("Data loaded, what metric do you want for weight? ")

    lower = []
    if len(steps) != 0:
        lower.append('steps')
    if len(perf) != 0:
        lower.append('perf')

    layout = [['weight'] * max(len(lower), 1)]
    if lower:
        layout.append(lower)

    fig, axd = plt.subplot_mosaic(layout, layout='constrained', figsize=(16,7))

    plot_weight(axd['weight'], weight, weightMetric)
    if 'steps' in axd:
        data1(axd['steps'], steps)
    if 'perf' in axd:
        data2(axd['perf'], perf)

    plt.show()
