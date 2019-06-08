#!/usr/bin/env python
# coding: utf-8

# # Data from firebase @udaipurvibes
# using firebase module 

# In[1]:


from firebase import firebase # firebase module
firebase = firebase.FirebaseApplication(
    'https://udaipur-vibes-230910.firebaseio.com/',None)

whole_data = firebase.get('/shop',None) # for geting the shop node, this is our whole data


# ## Printing & checking it's type our whole data

# In[2]:


print(whole_data) 
'''
this is a dictonary type data (json). We need to convert this data into pandas dataframe
'''


# ## Converting dictonary (json format) data into pandas data frame

# In[3]:


import pandas as pd
whole_data_frame = pd.DataFrame.from_dict(whole_data) # dict to pd data frame


# In[4]:


whole_data_frame # data comes in traits * shops, we need shops * traits
# We will transpose our data


# In[5]:


whole_data_frame = whole_data_frame.T # Transpose


# In[6]:


whole_data_frame # It is well formed whole data


# # We will filter data for particular shop
# shop = shop_name

# In[7]:


shop_name = 'Patanjali Shop, Udaipur' # This is a shop name which wil be displayed on the screen in string format


# In[8]:


shop_data_frame = whole_data_frame[whole_data_frame['shop_name'] == shop_name] # filtering data based on the shop_name


# In[9]:


shop_data_frame


# # Operations on data frame for DVs

# ### Value Coloumn

# In[10]:


shop_data_frame['quantity'] = shop_data_frame['quantity'].astype('int64')

shop_data_frame['sold_price'] = shop_data_frame['sold_price'].astype('int64')

''' 
converted dataframe objects to int type
'''


# In[11]:


shop_data_frame['product_total'] = shop_data_frame['quantity'] * shop_data_frame['sold_price']


# In[12]:


shop_data_frame


# In[13]:


shop_data_frame.sort_values(by='date', inplace=True, ascending=False) #sorted in order of newest first


# In[14]:


shop_data_frame


#  ### Date Time for the week bar graph 

# In[15]:


from datetime import datetime # python package is used ot calculate the current date/time

shop_data_frame['date'] = pd.to_datetime(shop_data_frame['date']) # converted into datetime type
shop_data_frame['day'] = shop_data_frame['date'].dt.day_name() #new coloumn for days


# In[16]:


shop_data_frame


# In[17]:


'''
we need the current time using which we can calculate the most recent data
'''
now = datetime.now()


# In[18]:


now


# In[19]:


'''
For particular day, we need to calculate total earning of day
'''
shop_data_frame['day_total'] = shop_data_frame.groupby(['day','date'])['product_total'].transform('sum')


# In[20]:


shop_data_frame['date'][0]


# # KPIs (Key Performance Indicators)
#     1. Sales Graph:
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     2. Gender Bar:
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     3. Pie Chart
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     4. Heat Map
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     5. Gauge Meter
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     6. Real-Time Tracker
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report

# # 1. Sales Graph
#     1. Daily Report
#     2. Weekly Report
#     3. Monthly Report
#     4. Yearly Report

# In[21]:


'''
here, week days is on x-axis
and week_price is on y-axix'''

# modules for ploting

import numpy as np
import matplotlib.pyplot as plt


# ## 1. Daily Report (Sales Graph)
#     Inputs: Last One Day of data_frame & their total Sales of that day, 
#     Outputs: Bar Chart (Day v/s Day's Sales)

# In[22]:


start_date = shop_data_frame['date'][0]
particular_date = start_date  # the particular date on which you want to see that how much we earned 
particular_day= shop_data_frame['day'][0]
day_list = ['Monday', 'Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']


# In[23]:


particular_total_sailings = shop_data_frame['day_total'][0]
for i in range(0,5):
    particular_total_sailings = np.append(particular_total_sailings,0)
    particular_day = np. append(particular_day,"")
    particular_date = np.append(particular_date,"")


# In[24]:


daily_sailings_report = plt.bar(particular_day, particular_total_sailings, align='center', edgecolor='bk',color='b',width = 0.1)
plt.xlabel("Day" + ": "+str(start_date.day) + "-" + str(start_date.month)+"-" + str(start_date.year))
plt.ylabel('Sales in Rupee')
title = 'Sales Report ' + "(" + str(start_date.day) + "-" + str(start_date.month)+"-" + str(start_date.year) + ")"
plt.title(title)
plt.legend("₹")

plt.ylim(0,max(particular_total_sailings) + 100)
plt.figure(figsize=(4,2)) #for changing figure size
plt.show()
#Perfect Weekly Report
# For Bugs Quiry: You are welcomed.


# In[ ]:





# ## 2. Weekly Report (Sales Graph)
#     Input: Last seven days of data_frame & their total sellings of each day,
#     Output: Bar chart (Week Days v/s Total Product Selling)

# In[25]:


'''
we will use now as our current date and time
'''
start_date = shop_data_frame['date'][0]
last_date = shop_data_frame['date'][0] - pd.DateOffset(weeks=1)
week_days = shop_data_frame['day'][0]

week_list = ['Monday', 'Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
week_day_index = week_list.index(week_days)
week_days_list=[]
for i in range(week_day_index, -1,-1):
    week_days_list.append(week_list[i])
for i in range(6, week_day_index,-1):
    week_days_list.append(week_list[i])


# In[26]:


week_days_list


# In[27]:


shop_data_frame['week_no'] = shop_data_frame['date'].dt.week


# In[28]:


shop_data_frame


# In[29]:


'''We will calculate week earning using the date values because,
there could be multiple dates on which days are similar'''
def find_index(date):
    for i in range(0,shop_data_frame['date'].count()):
        if(date == shop_data_frame['date'][i]):
            return i
    return 0

week_earnings = []
date = shop_data_frame['date'][0]
week_earnings.append(shop_data_frame['day_total'][0])
for i in range(1,7,1):
    date -=pd.DateOffset(days=1)
    index = find_index(date)
    if(index==0):
        week_earnings.append(0)
    else:
        value = shop_data_frame['day_total'][index]
        week_earnings.append(value)


# In[30]:


date


# In[31]:


week_earnings


# In[32]:


week_days_list


# In[33]:


for i in range(0,7):
    week_days_list[i] = week_days_list[i][0:3]


# In[34]:


week_days_list


# In[35]:


weekly_sailing_report = plt.bar(week_days_list, week_earnings, align='center', edgecolor='bk',color='b',width = 0.7)
plt.xlabel('Week Days')
plt.ylabel('Sales in Rupee')
title = "Sales" + " (" + str(start_date.day)+"-"+str(start_date.month)+"-"+str(start_date.year)+" to "+str(last_date.day)+"-"+str(last_date.month)+"-"+str(last_date.year)+ ")"
plt.title(title)
plt.legend("₹")
plt.ylim(0,max(week_earnings) + 100)
plt.figure(figsize=(400,20)) #for changing figure size
plt.show()
#Perfect Weekly Report
# For Bugs Quiry: You are welcomed.


# ## 3. Monthly Report (Sales Graph)
#     Input: Sailing data of one month
#     Output: Days v/s Sailings Bar Graph

# In[36]:


'''
We will use last value as our current date & time
'''
current_date = shop_data_frame['date'][0]
current_month = current_date.month
last_date =current_date - pd.DateOffset(days=current_date.day) + pd.DateOffset(months=1)
start_date = current_date - pd.DateOffset(days=current_date.day)
total_days = (last_date-start_date).days
month_days_list =[[1,7],[8,14],[15,21],[22,28]]
monthly_sailings_new=["1-7","8-14","15-21","21-28"]
if total_days==29:
    month_days_list.append([29])
    monthly_sailings_new("29")
elif total_days==30:
    month_days_list.append([29,30])
    month_sailings_new.append("29-30")
elif total_days==31:
    month_days_list.append([29,31])
    monthly_sailings_new.append("29-31")


# In[37]:


month_days_list


# In[38]:


monthly_sailings=[]
def total_sailings(fs, range_date):
    start = fs[0]
    sd = range_date+pd.DateOffset(days=start)
    end = fs[1]
    ed = range_date+pd.DateOffset(days=end)
    temp_data_frame = (shop_data_frame['date'] >= sd )& (shop_data_frame['date']<=ed)
    new_df = shop_data_frame.loc[temp_data_frame]
    total_sum = new_df['product_total'].sum()
    return total_sum


# In[39]:


ler = len(month_days_list)
for i in range(0,ler,1):
    calculated_total_sailing = total_sailings(month_days_list[i],start_date)
    monthly_sailings.append(calculated_total_sailing)


# In[40]:


monthly_sailings


# In[41]:


monthly_sailing_report = plt.bar(monthly_sailings_new, monthly_sailings, align='center', edgecolor='bk',color='b',width = 0.7)
plt.xlabel('Days')
plt.ylabel('Sales in Rupee')
month_list = ["January","February","March","April","May","June","July", "August", "September", "October", "November", "December"]
title = 'Sales Report' + " (" + str(month_list[start_date.month - 1])+ ")";
plt.title( title)
plt.legend("₹")
plt.ylim(0,max(monthly_sailings) + 100)
plt.figure(figsize=(400,20)) #for changing figure size
plt.show()
#Perfect Weekly Report
# For Bugs Quiry: You are welcomed.


# In[ ]:





# ## 4. Yearly Report (Sales Graph)
# Input: Last one year data_frame & their total Sales of each day 
# 
# Output: Bar chart (Months v/s Total Product Sales)

# In[42]:



shop_data_frame['month'] = shop_data_frame['date'].dt.month_name() #new coloumn for days
shop_data_frame['year'] = shop_data_frame['date'].dt.year
'''
we will use now as our current date and time
'''
start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(years=1)
year_month= shop_data_frame['month'][0]
month_list = ["January","February","March","April","May","June","July", "August", "September", "October", "November", "December"]

year_month_index = month_list.index(year_month)
year_month_list=[]
for i in range(year_month_index, -1,-1):
    year_month_list.append(month_list[i])
for i in range(11,year_month_index, -1):
    year_month_list.append(month_list[i])


# In[43]:


year_month_list


# In[44]:


'''We will calculate month earning using the date values because,
there could be multiple dates on which months are similar'''
shop_data_frame['month_total']= shop_data_frame.groupby(['month','year'])['product_total'].transform('sum')
shop_data_frame


# In[45]:


month_earnings = []
month_current = shop_data_frame['date'][0].month
year_current = shop_data_frame['date'][0].year

def find_month_total(m,y):
    for i in range(0, shop_data_frame['date'].count()):
        if shop_data_frame['date'][i].month ==m:
            if shop_data_frame['date'][i].year ==y:
                return shop_data_frame['month_total'][i]
    return 0;

for i in range(month_current, 0, -1):
    value=0
    value = find_month_total(i,year_current)
    month_earnings.append(value)
for j in range(12, month_current, -1):
    value =0
    value = find_month_total(j, year_current-1)
    month_earnings.append(value)
    


# In[46]:


month_earnings


# In[47]:


shop_data_frame


# In[48]:


for i in range(0,12):
    year_month_list[i] = year_month_list[i][0:3]


# In[49]:


yearly_sailing_report = plt.bar(year_month_list, month_earnings, align='center', edgecolor='bk',color='b',width = 0.7)
plt.xlabel('Months')
plt.ylabel('Sales in Rupee')
title = 'Sales Report' + " (" +str(last_date.year)+"-"+str(start_date.year) +")"
plt.title(title)
plt.legend("₹")
plt.ylim(0,max(month_earnings) + 100)
plt.figure(figsize=(400,20)) #for changing figure size
plt.show()


# # 2. Gender Bar
#     1. Daily Report
#     2. Weekly Report
#     3. Monthly Report
#     4. Yearly Report
# 

# ## 1. Daily Report (Gender Bar)
# Input: No. of Males & Females customers in a day, 
# Output: Gender v/s % Graph

# In[50]:


start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(days=0)


# In[51]:


gender_data_frame = (shop_data_frame['date'] == start_date )


# In[52]:


gender_data_frame


# In[53]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[54]:


tmp


# In[55]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[56]:


print(total_male,total_female)


# In[57]:


total_persons = total_male + total_female


# In[58]:


percentage_male =(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[59]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[60]:


gender_bar_daily = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
title = "Gender Bar" + " (" + str(start_date.day)+"-"+ str(start_date.month)+"-"+ str(start_date.year) + ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# ## 2. Weekly Report (Gender Bar)
# Input: No. of Male & Female customers in a week (seven days), 
# Output: Gender v/s % bar graph 

# In[61]:


start_date= shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(weeks=1)


# In[62]:


gender_data_frame = (shop_data_frame['date'] <= start_date )& (shop_data_frame['date']>=last_date)


# In[63]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[64]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[65]:


total_persons = total_male + total_female


# In[66]:


percentage_male=(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[67]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[68]:


weekly_gender_bar_graph = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
title = "Gender Bar" + " (" + str(start_date.day)+"-"+str(start_date.month)+"-"+str(start_date.year)+" to "+str(last_date.day)+"-"+str(last_date.month)+"-"+str(last_date.year)+ ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# ## 3. Monthly Report (Gender Bar)
# Input: No. of Males & Females customers in a month, 
# Outputs: Gender v/s % Graph

# In[69]:


start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(months=1)


# In[70]:


gender_data_frame = (shop_data_frame['date'] <= start_date )& (shop_data_frame['date']>=last_date)


# In[71]:


gender_data_frame


# In[72]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[73]:


tmp


# In[74]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[75]:


print(total_male,total_female)


# In[76]:


total_persons = total_male + total_female


# In[77]:


percentage_male =(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[78]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[79]:


monthly_gender_bar_graph = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
month_list_tmp = ["January","February","March","April","May","June","July", "August", "September", "October", "November", "December"]
title = "Gender Bar" + " (" + str(month_list_tmp[start_date.month-1])+"-"+str(start_date.year) + ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# ## 4. Yearly Report (Gender Bar)
# Inputs: No. of Male & Female customers in a year, 
# Outputs: Gender v/s % Graph

# In[80]:


start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(years=1)


# In[81]:


gender_data_frame = (shop_data_frame['date'] <= start_date )& (shop_data_frame['date']>=last_date)


# In[82]:


gender_data_frame


# In[83]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[84]:


tmp


# In[85]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[86]:


print(total_male,total_female)


# In[87]:


total_persons = total_male + total_female


# In[88]:


percentage_male =(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[89]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[90]:


yearly_gender_bar_graph = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
title = "Gender Bar" + " (" + str(start_date.year) + ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# In[ ]:





# # 3. Pie Chart 
#     1. Daily Report
#     2. Weekly Report
#     3. Monthly Report
#     4. Yearly Report
#  ## Distributor --> Shopkeeper --> Customer

# ## Equation for calculating the Purchase , Discount, and Profit 
# ###             (In reference of shopkeeper)
# #### <font color=blue> Let, x = purchase from distributor (user input)</font> <br>
# #### <font color = blue>     y = discount to customer (user input),</font><br>
# #### <font color = blue>     z = profit to shopkeeper, and </font><br>
# #### <font color = blue>     t = sold to customer (user input)</font><br>
# 
# \begin{align}
# t  =  (x + y + z) \\
# z = t - (x + y)
# \end{align}

# # 1. Daily Report (Pie Chart)
#     Inputs: Product Sold to customer in rupee, Product Purchased from distributor in rupee, and DIscount amount given to customer
#     Outputs: Pie Chart of Purchase v/s Discount v/s Profit

# In[91]:


shop_data_frame


# In[92]:


shop_data_frame['actual_price_total'] = shop_data_frame['actual_price'] * shop_data_frame['quantity']


# In[93]:


start_date = shop_data_frame['date'][0]
end_date = start_date

tmp_df = (shop_data_frame['date'] == start_date)


# In[94]:


new_df = shop_data_frame.loc[tmp_df]


# In[95]:


new_df


# In[96]:


discount_total = new_df['discount'].sum()


# In[97]:


discount_total


# In[98]:


actual_total = new_df['actual_price_total'].sum()


# In[99]:


actual_total


# In[100]:


sold_total = new_df['product_total'].sum()


# In[101]:


sold_total


# In[102]:


profit_total = sold_total - (actual_total + discount_total)


# In[103]:


profit_total


# In[104]:


discount_percentage = (discount_total / sold_total) * 100
actual_percentage = (actual_total/ sold_total) * 100
profit_percentage = (profit_total / sold_total) * 100
sold_total_tmp = (profit_total+actual_total)*100/sold_total


# In[105]:


print(discount_percentage, actual_percentage, profit_percentage,sold_total_tmp)


# In[ ]:





# In[106]:


labels1 = ['Profit','Purchase','Discounts']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);
title = "Pie Chart " +"("+ str(start_date.day) +"-" + str(start_date.month)+"-" + str(start_date.year) +")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sold_total_tmp,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=45)
plt.tight_layout()
plt.show()


# In[ ]:





# # 2. Weekly Report (Pie Chart)
#     Inputs: particular week data of discount, actual price, and sold price
#     Outps: Pie Chart of Profit vs Discounts vs Purchase, and Sold vs Discount

# In[107]:


start_date = shop_data_frame['date'][0]
end_date = start_date - pd.DateOffset(weeks=1)
print(start_date, " to ",end_date)


# In[108]:


tmp_df = (shop_data_frame['date'] <= start_date) & (shop_data_frame['date'] >=end_date)


# In[109]:


new_df = shop_data_frame.loc[tmp_df]


# In[110]:


new_df


# In[111]:


discount_total = new_df['discount'].sum()
actual_price_total = new_df['actual_price_total'].sum()
sold_total = new_df['product_total'].sum()
profit_total = sold_total - (actual_price_total + discount_total)
sold = profit_total + actual_price_total
print(discount_total,actual_price_total,sold_total, profit_total," and ",sold)


# In[112]:


discount_percentage = (discount_total/sold_total)*100
profit_percentage = (profit_total/sold_total) * 100
actual_percentage = (actual_price_total/sold_total) * 100
sold_percentage = profit_percentage + actual_percentage
print(discount_percentage,", ", profit_percentage,", ",actual_percentage,"and ", sold_percentage)


# In[113]:


labels1 = ['Profit','Purchase','Discount']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
title = "Pie Chart (" + str(start_date.day) +"-" + str(start_date.month) + "-" + str(start_date.year) + " to " + str(end_date.day) + "-" + str(end_date.month) +"-" + str(end_date.year)+")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sold_percentage,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=43)
plt.tight_layout()
plt.show()


# In[ ]:





# # 3. Monthly Report (Pie Chart)
#     Inputs: Monthly discounts, actual price, and sold price
#     Outputs: Pie Chart on Purchase vs Profit vs Discounts, and Sold vs Discount

# In[114]:


start_date = shop_data_frame['date'][0] # starting date from which we will look at data
end_date = start_date - pd.DateOffset(months=1) # ending date till we will look at data


# In[115]:


tmp_df = (shop_data_frame['date']<=start_date) & ( shop_data_frame['date']>=end_date)


# In[116]:


new_df = shop_data_frame.loc[tmp_df]


# In[117]:


new_df


# In[118]:


discount_total = new_df['discount'].sum()
sold_total = new_df['product_total'].sum()
actual_total =new_df['actual_price_total'].sum()
profit_total = sold_total - (actual_total+discount_total)
sales_total = actual_total + profit_total
print(discount_total,sold_total,actual_total,profit_total,sales_total)


# In[119]:


discount_percentage = (discount_total / sold_total)*100
actual_percentage= (actual_total/sold_total) * 100
profit_percentage = (profit_total/sold_total) * 100
sales_percentage =actual_percentage + profit_percentage
print(discount_percentage,actual_percentage,profit_percentage,sales_percentage)


# In[120]:


labels1 = ['Profit','Purchase','Discount']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
title = "Pie Chart (" + str(start_date.day) +"-" + str(start_date.month) + "-" + str(start_date.year) + " to " + str(end_date.day) + "-" + str(end_date.month) +"-" + str(end_date.year)+")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sales_percentage,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=43)
plt.tight_layout()
plt.show()


# In[ ]:





# # 4. Yearly Report (Pie Chart)
#     Inputs: Yearly discount, profit, actual price
#     Outputs: Pie Chart on Profit vs Discount vs Purchase, and Sales vs Discount

# In[121]:


start_date = shop_data_frame['date'][0]
end_date = start_date - pd.DateOffset(years=1)
print(start_date, end_date)


# In[122]:


tmp_df = (shop_data_frame['date']<= start_date) &(shop_data_frame['date']>=end_date)


# In[123]:


tmp_df


# In[124]:


new_df = shop_data_frame.loc[tmp_df]


# In[125]:


new_df


# In[126]:


discount_total = new_df['discount'].sum()
actual_total = new_df['actual_price_total'].sum()
sold_total = new_df['product_total'].sum()
profit_total = sold_total - (actual_total+discount_total)
print(discount_total,actual_total,sold_total,profit_total)


# In[127]:


discount_percentage = (discount_total/sold_total) * 100
actual_percentage = (actual_total/sold_total) * 100
profit_percentage  = (profit_total/sold_total) * 100
sales_percentage = actual_percentage + profit_percentage
print(discount_percentage,actual_percentage,profit_percentage,sales_percentage)


# In[128]:


labels1 = ['Profit','Purchase','Discount']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
title = "Pie Chart (" + str(start_date.day) +"-" + str(start_date.month) + "-" + str(start_date.year) + " to " + str(end_date.day) + "-" + str(end_date.month) +"-" + str(end_date.year)+")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sales_percentage,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=43)
plt.tight_layout()
plt.show()


# In[ ]:





# # 3. Heat Map
#     a. Daily Report
#     b. Weekly Report
#     c. Monthly Report
#     d. Yearly Report

# In[129]:


# modules for the heat map: we will  prefer seaborn becaue, It has better visualization
import seaborn as sns
import pandas as pd
import numpy as np


# # 1. Daily Report
#     Inputs: Items vs quantity
#     Outputs: Heat map of items vs items' quantity vs Date

# In[130]:


shop_data_frame


# In[131]:


particular_date = shop_data_frame['date'][0]
print(particular_date)


# In[132]:


tmp_df = (shop_data_frame['date'] == date)


# In[133]:


new_df = shop_data_frame.loc[tmp_df]


# In[134]:


new_df


# In[135]:


new_df


# In[136]:


new_df['product_group_quantity'] = new_df.groupby(['items','date'])['quantity'].transform('sum')


# In[137]:


new_df


# In[138]:


new_items = []
new_quantity =[]
for i in range(0, new_df['items'].size,1):
    new_items.append(str(new_df['items'][i]))
    new_quantity.append(int(new_df['product_group_quantity'][i]))


# In[139]:


new_items


# In[140]:


new_quantity


# In[141]:


# library
import seaborn as sns
import pandas as pd
import numpy as np
 
# Create a dataset (fake)
df = pd.DataFrame(new_quantity, columns=new_items,index=["01/01/2019"])
    #colum[1]=  
          
p1=sns.set_style("ticks")
plt.figure(figsize=(8,8))
p1 = sns.heatmap(df,cmap ="RdYlGn", linewidths=2,annot=True,annot_kws={"size": 180},linecolor="black")
plt.savefig('daily_heat_map.png',format='png',dpi=1100)


# In[ ]:





# # 2. Weekly Report (Heat Map)
#     Inputs: Weekly Data of Discount, Actual Price, and Sold Price
#     Outputs: Heat Map between Quantity vs Items vs Dates

# In[142]:


start_date = shop_data_frame['date'][0]
end_date = start_date -pd.DateOffset(weeks=1)
print(start_date,end_date)


# In[143]:


tmp_df = (shop_data_frame['date']<= start_date) & (shop_data_frame['date']>=end_date)


# In[144]:


new_df = shop_data_frame.loc[tmp_df]
new_df['dates'] = new_df['shop_name']
for i in range(0, new_df['date'].size,1):
    new_df['dates'][i] = str(new_df['date'][i].day) + "-" +str(new_df['date'][i].month) + "-" + str(new_df['date'][i].year)


# In[145]:


new_df


# In[146]:


new_df['product_group_quantity_daily'] = shop_data_frame.groupby(['items','date'])['quantity'].transform('sum')
new_df.index = new_df.index[0:12]


# In[147]:


table_df = pd.pivot_table(new_df, values=['quantity'], index=['dates'], columns=['items'], fill_value=0, margins=False, dropna=True, margins_name='All')


# In[148]:


table_df
table_df.columns = table_df.columns.droplevel([0])


# In[149]:


weekly_heat_map=sns.set_style("ticks")
plt.figure(figsize=(30,30))
sns.set(font_scale= 5)
weekly_heat_map= sns.heatmap(table_df,cmap ="RdYlGn",robust=False, vmin=0,linewidths=2,annot=True,annot_kws={"size": 60},linecolor="black")
weekly_heat_map.set_xticklabels(table_df.columns,rotation=52, ha='right')
weekly_heat_map.set_yticklabels(table_df.index,rotation=0, ha='right')
plt.savefig('weekly_heat_map.png',format='png',dpi=1000)


# In[ ]:





# # 3. Monthly Report (Heat Map)
#     Inputs: Items of month & their quantity with respect to date
#     Outpus: Heat Map of Items vs quantity vs date

# In[150]:


shop_data_frame


# In[151]:


start_date = shop_data_frame['date'][0]
end_date = start_date - pd.DateOffset(months=1)
print(start_date,end_date)


# In[152]:


logic_tmp = (shop_data_frame['date'] <= start_date) & (shop_data_frame['date']>end_date)


# In[153]:


splitted_df = shop_data_frame.loc[logic_tmp]


# In[154]:


splitted_df


# In[155]:


new_df['product_group_quantity_daily'] = shop_data_frame.groupby(['items','date'])['quantity'].transform('sum')
new_df


# In[ ]:





# In[156]:


'''
We will use last value as our current date & time
'''
current_date =start_date
current_month = current_date.month
last_date =current_date - pd.DateOffset(days=current_date.day) + pd.DateOffset(months=1)
start_date = current_date - pd.DateOffset(days=current_date.day)
total_days = (last_date-start_date).days
month_days_list =[[1,7],[8,14],[15,21],[22,28]]
monthly_sailings_new=["1-7","8-14","15-21","21-28"]
if total_days==29:
    month_days_list.append([29])
    monthly_sailings_new("29")
elif total_days==30:
    month_days_list.append([29,30])
    monthly_sailings_new.append("29-30")
elif total_days==31:
    month_days_list.append([29,31])
    monthly_sailings_new.append("29-31")


# In[157]:


month_days_list


# In[159]:


new_df['date']
mid_date = start_date
mid_date -= pd.DateOffset(weeks=1)


# In[161]:


logic_1 = (new_df['date'] <= start_date) & (new_df['date'] > mid_date)
df_1 = new_df.loc[logic_1]
start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
mid_date -=pd.DateOffset(weeks=1)
logic_2 = (new_df['date'] <= start_date) & (new_df['date'] > mid_date)
df_2 = new_df.loc[logic_2]
start_date = mid_date
mid_date  -= pd.DateOffset(weeks=1)
logic_3 = (new_df['date'] <= start_date) & (new_df['date'] > mid_date)
df_3 = new_df.loc[logic_3]
start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
logic_4 = (new_df['date'] <= start_date) & (new_df['date'] > mid_date)
df_4 = new_df.loc[logic_4]
start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
logic_5 = (new_df['date'] <= start_date) & (new_df['date'] > mid_date)
df_5 = new_df.loc[logic_5]
start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
logic_6 = (new_df['date'] <= start_date) & (new_df['date'] > mid_date)
df_6 = new_df.loc[logic_6]
start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
logic_7 = (new_df['date'] <= start_date) & (new_df['date'] > mid_date)
df_7 = new_df.loc[logic_7]


# In[162]:


clean_df = pd.concat([df_1, df_2, df_3, df_4, df_5,df_6,df_7])


# In[163]:


clean_df


# In[ ]:





# In[ ]:





# In[ ]:



