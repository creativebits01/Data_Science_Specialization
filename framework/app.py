#importing the flask module
from flask import Flask, render_template, request  # render_template is used for integrating with .html files



# creating the object of the Flask class
# WSGI APPLICATION
app = Flask(__name__)



# these routes are working as a address for the webpages of the webapp

@app.route("/") # "/" will connect the main page to the rout
def welcome():  # when someone will visit the main page, this function will run
    return "welcome the flask web app!"

@app.route("/contacts")
def contacts():
    return "welcome to the contacts page!, this is the new one"


'''
    this route will have a html page integrated with
   our webapp through render_template class
'''
@app.route("/html")
def html_page():
    return render_template("index.html")

'''
    applying post and get method inside rout with help of request, 
    with GET we can retrive information from the server with help
    of a simple query,
    with POST we can send some information to the server.
'''
@app.route("/submit", methods = ['GET', 'POST'])
def form():
    if request.method == 'POST':
        # we can retrive the name passed through html form
        name = request.form["name"]
        return f'Hello {name}'
    return render_template('form.html')

# this method can stop the file from runing implicitly after importing in another file
if __name__ == "__main__":
    # debug parameter will automatically restart the server if we make any changes
    app.run(debug= True)