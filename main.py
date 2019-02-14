from flask import Flask, render_template,url_for,flash,redirect
from forms import RegistrationForm, LoginForm
app = Flask(__name__)
app.config['SECRET_KEY'] = 'de232c9c87a755b77cc074114eef7d17'


posts = [
{
'shopkeeper':'Rajesh',
'shop':'Patanjali Shop, Udaipur',
'improvement':'5,000 Rupee',
'date_posted':'Jan, 2019'
},
{
'shopkeeper':'Sanjay',
'shop':'Sikha Shop, Udaipur',
'improvement':'2,000 Rupee',
'date_posted':'Dec, 2018'
},
{
'shopkeeper':'Mahesh',
'shop':'Myntra Shop, Udaipur',
'improvement':'2,500 Rupee',
'date_posted':'Nov, 2018'
},
{
'shopkeeper':'Rajesh',
'shop':'BigBazar Shop, Udaipur',
'improvement':'1,500 Rupee',
'date_posted':'Oct, 2018'
},
{
'shopkeeper':'Darshan',
'shop':'Disha Shop, Udaipur',
'improvement':'6,000 Rupee',
'date_posted':'Sept, 2018'
}

]
@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html', posts=posts,title='Local Buddy')

@app.route("/datavisualization")
def datavisualization():
    return render_template('datavisualization.html',title='My Data Visualization')

@app.route("/register", methods=['GET','POST'])
def register():
    form=RegistrationForm()
    if form.validate_on_submit():
        flash(f'Account Created for {form.username.data}!','success')
        return redirect(url_for('home'))

    return render_template('register.html',title='Register',form=form)
@app.route("/login")
def login():
    form=LoginForm()
    if form.validate_on_submit():
        flash(f'You entered in your account :) {form.email.data}!','success')
        return redirect(url_for('datavisualization'))
    return render_template('login.html',title='Login',form=form)

@app.route("/myshop")
def myshop():
	return render_template('myshop.html')

if __name__ == '__main__':
    app.run(debug=True)
