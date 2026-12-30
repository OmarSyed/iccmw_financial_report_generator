import pandas as pd

filename = input("Enter Paypal file name: ")
data = pd.read_csv(filename)
result_data_frame = {'Date': [],
                     'Name': [],
                     'Email': [],
                     'Shipping Address': [],
                     'Gross': [],
                     'Phone Number': [],
                     }

for row in data.itertuples():
    if row[10] not in