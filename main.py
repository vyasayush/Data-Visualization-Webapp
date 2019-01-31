from flask import Flask,render_template,request,url_for

#EDA Packages
import pandas as pd
import numpy as np
# ML Packages


app = Flask(__name__)

@app.route("/")
def index():
	return render_template("index.html")

@app.route("/")
def predict():
	import numpy as np
	import matplotlib.pyplot as plt
	
	x=["Sun","Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
	y=[30,40,55,50,70,45,40,60]
	
	p1 = plt.bar(x,y)
	plt.xlabel('Days')
	plt.ylabel('Sales')
	plt.title('Weekly Report')
	plt.legend("S")
	plt.ylim(0,100)
	plt.show()
	
	
	x=["Male","Female"];
	y=[70,30];
	p2=plt.bar(x,y,0.2,align='center',color=["blue", "red"]);
	plt.ylim(0,100);
	plt.xlim();
	plt.xlabel("Gender");
	plt.ylabel("%");
	plt.title("Gender Bar");
	plt.legend("%");
	plt.show();
	#pie chart, where the slices will be ordered and plotted  counter-clockwise:
	labels = ['Profit', 'Purchase', 'Discounts']
	sizes = [12,82,6];
	explode = (0.4,0,0.3); #only "explode" the 2nd slice (i.e. 'Purchase')
	color=['gold','yellowgreen','lightcoral','lightskyblue']
	fig1, ax1 = plt.subplots();
	ax1.pie(sizes, explode=explode, labels=labels, colors=color, autopct='%1.1f%%', shadow=True, startangle= 23)
	ax1.axis('equal') #Equal aspect ratio ensures that pie is drawn as a circle
	plt.show()
	
	# library
	import seaborn as sns
	import pandas as pd
	 
	# Create a dataset (fake)
	df = pd.DataFrame([
	    [32,28,25,24,20],
	    [19,17,16,16,16],
	    [16,15,15,15,14],
	    [14,14,14,13,13],
	    [13,12,12,11,11],
	    [10,10,7,6,0]
	], columns=["Milk","Pen","Text Book","Power Vita","Pepsi"])
	    #colum[1]=
	          # ["01/01/2019","02/01/2019","03/01/2019","04/01/2019","05/01/2019","06/01/2019"]
	# Default heatmap: just a visualization of this square matrix
	p1=sns.set_style("ticks")
	p1 = sns.heatmap(df,cmap ="RdYlGn",linewidths=1,linecolor="black",annot=True)
	
	
	"""
	Copyright (C) 2018 FireEye, Inc., created by Andrew Shay. All Rights Reserved.
	"""
	import PIL
	
	from PIL import Image
	
	percent = 0  # Percent for gauge
	output_file_name = 'new_gauge_meter.png'
	
	# X and Y coordinates of the center bottom of the needle starting from the top left corner
	#   of the image
	x = 825
	y = 825
	loc = (x, y)
	
	percent = percent / 100
	rotation = 180 * percent  # 180 degrees because the gauge is half a circle
	rotation = 90 - rotation  # Factor in the needle graphic pointing to 50 (90 degrees)
	
	dial = Image.open('nd.png')
	dial = dial.rotate(rotation, resample=PIL.Image.BICUBIC, center=loc)  # Rotate needle
	
	gauge = Image.open('gg.png')
	gauge.paste(dial, mask=dial)  # Paste needle onto gauge
	#gauge.save(output_file_name)
	
	y1=[10,12,14,8,1,10,3,19,10,20];
	x1=["8AM","9AM","10AM","11AM","12PM","1PM","2PM","3PM","4PM","5PM"]
	plt.subplot(2,1,1)
	plt.plot(x1,y1,'+-')
	plt.ylim(-5,25,0.5)
	plt.xlim(0,12)
	plt.title('Real-Time Sales')
	plt.ylabel('Sales')
	plt.xlabel('Hours')
	return render_template('results.html')
	


if __name__ == '__main__':
	app.run(host="127.0.0.1",port=8080,debug=True)