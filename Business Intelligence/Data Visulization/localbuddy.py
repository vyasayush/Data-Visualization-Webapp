from firebase import firebase # firebase module
firebase = firebase.FirebaseApplication(
    'https://udaipur-vibes-230910.firebaseio.com/',None)

whole_data = firebase.get('/shop',None) # for geting the shop node, this is our whole data

print(whole_data) 
'''
this is a dictonary type data (json). We need to convert this data into pandas dataframe
'''

import pandas as pd
whole_data_frame = pd.DataFrame.from_dict(whole_data) # dict to pd data frame

whole_data_frame # data comes in traits * shops, we need shops * traits
# We will transpose our data

whole_data_frame = whole_data_frame.T # Transpose

whole_data_frame # It is well formed whole data

shop_name = 'Patanjali Shop, Udaipur' # This is a shop name which wil be displayed on the screen in string format

shop_data_frame = whole_data_frame[whole_data_frame['shop'] == shop_name] # filtering data based on the shop_name

shop_data_frame

shop_data_frame['Quantity'] = shop_data_frame['Quantity'].astype('int64')

shop_data_frame['price'] = shop_data_frame['price'].astype('int64')

''' 
converted dataframe objects to int type
'''

shop_data_frame['product_total'] = shop_data_frame['Quantity'] * shop_data_frame['price']
shop_data_frame

shop_data_frame.sort_values(by='date', inplace=True, ascending=False) #sorted in order of newest first

shop_data_frame

from datetime import datetime # python package is used ot calculate the current date/time

shop_data_frame['date'] = pd.to_datetime(shop_data_frame['date']) # converted into datetime type
shop_data_frame['day'] = shop_data_frame['date'].dt.day_name() #new coloumn for days

shop_data_frame

'''
we need the current time using which we can calculate the most recent data
'''
now = datetime.now()

now
'''
For particular day, we need to calculate total earning of day
'''
shop_data_frame['day_total'] = shop_data_frame.groupby(['day','date'])['product_total'].transform('sum')

shop_data_frame['date'][0]

