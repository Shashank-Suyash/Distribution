import random
import plotly.express as px
import plotly.figure_factory as ff

count = []
dice_result = []

for i in range(0, 100):
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    dice_result.append(dice1 + dice2)
    count.append(i)

print(count,dice_result)

fig = ff.create_distplot([dice_result], ["result"])

fig.show()
import csv
import pandas as pd


data = pd.read_csv("data_but.csv")

fig = ff.create_distplot([data ["Height(Inches)"].tolist() ], ["Height"], show_hist=False)


fig.show()

data = pd.read_csv("data_but.csv")

fig = ff.create_distplot([data ["Weight(Pounds)"].tolist() ], ["Weight"], show_hist=False)


fig.show()