import pandas as pd

data = {'Project': ['AI','Automation','Security'], 'Impact': [90, 75, 85]}
df = pd.DataFrame(data)
print(df.describe())
